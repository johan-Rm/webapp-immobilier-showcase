"""Read only the submitted SonarCloud analysis from the Linux CLI."""
from dataclasses import dataclass, field
from http.client import HTTPException, HTTPSConnection
import json
import re
import signal
import time

IDENTIFIER = re.compile(r"[A-Za-z0-9_-]{1,128}")
RATINGS = ("new_reliability_rating", "new_security_rating", "new_maintainability_rating")
HOTSPOTS = "new_security_hotspots_reviewed"
LIMIT = 120
INTERVAL = 5


@dataclass(frozen=True)
class Result:
    processing: str
    gate: str | None = None
    measures: dict[str, float] = field(default_factory=dict)
    problem: str | None = None


def request(path, token, deadline):
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise TimeoutError
    # Fixed origin, TLS verification, no redirects or environment proxy.
    connection = HTTPSConnection("sonarcloud.io", timeout=remaining)
    try:
        connection.request("GET", path, headers={"Authorization": f"Bearer {token}"})
        response = connection.getresponse()
        if response.status in (401, 403):
            raise PermissionError
        if response.status != 200:
            raise OSError
        body = response.read(262145)
        if len(body) > 262144:
            raise ValueError
        return json.loads(body)
    finally:
        connection.close()


def measures(conditions):
    if not isinstance(conditions, list):
        raise ValueError
    values = {}
    seen = set()
    for condition in conditions:
        if not isinstance(condition, dict):
            raise ValueError
        key = condition.get("metricKey")
        if key not in (*RATINGS, HOTSPOTS):
            continue
        if key in seen:
            raise ValueError
        seen.add(key)
        raw = condition.get("actualValue")
        if not isinstance(raw, (str, int, float)) or isinstance(raw, bool):
            continue
        try:
            value = float(raw)
        except (ValueError, OverflowError):
            continue
        if key == HOTSPOTS and 0 <= value <= 100:
            values[key] = value
        elif key in RATINGS and value in range(1, 6):
            values[key] = value
    return values


def expire(signum, frame):
    raise TimeoutError


def follow(task_id: str, project: str, token: str) -> Result:
    if not token or not IDENTIFIER.fullmatch(task_id):
        return Result("UNKNOWN", problem="requête invalide")
    processing = "UNKNOWN"
    deadline = time.monotonic() + LIMIT
    # Socket timeouts alone cannot bound DNS resolution or a trickling response.
    previous = signal.signal(signal.SIGALRM, expire)
    try:
        signal.setitimer(signal.ITIMER_REAL, LIMIT)
        while True:
            task = request(f"/api/ce/task?id={task_id}", token, deadline)["task"]
            if task["id"] != task_id or task["componentKey"] != project or task["type"] != "REPORT":
                raise ValueError
            status = task["status"]
            if status in ("FAILED", "CANCELED"):
                return Result(status)
            if status == "SUCCESS":
                processing = status
                break
            if status not in ("PENDING", "IN_PROGRESS"):
                raise ValueError
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise TimeoutError
            time.sleep(min(INTERVAL, remaining))

        analysis = task["analysisId"]
        if not IDENTIFIER.fullmatch(analysis):
            raise ValueError
        gate = request(f"/api/qualitygates/project_status?analysisId={analysis}", token, deadline)["projectStatus"]
        if time.monotonic() >= deadline:
            raise TimeoutError
        if gate["status"] not in ("OK", "ERROR", "WARN", "NONE"):
            raise ValueError
        return Result(processing, gate["status"], measures(gate.get("conditions", [])))
    except TimeoutError:
        problem = "délai dépassé"
    except PermissionError:
        problem = "accès refusé"
    except (OSError, HTTPException):
        problem = "service indisponible"
    except (KeyError, TypeError, ValueError, RecursionError):
        problem = "réponse invalide"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)
    return Result(processing, problem=problem)
