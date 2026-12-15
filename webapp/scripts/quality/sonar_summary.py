"""Public SonarQube output: only validated results and fixed warning labels."""

from collections import Counter
import re
from urllib.parse import urlencode

from sonar_result import HOTSPOTS, RATINGS, Result


WARNING_TYPES = {
    "The following properties are configured but have no effect": "configuration ignorée",
    "Failed to send the architecture analysis report": "rapport d’architecture",
    "Failed to publish the sensor cache": "cache",
    "Unable to get a valid mac address": "adresse réseau",
    "Retrieving only language associated files": "sélection par langage",
}


def warnings(log: bytes) -> str:
    counts = Counter()
    for line in log.decode(errors="replace").splitlines():
        match = re.match(r"^(?:[\d:.]+\s+)?WARN\s+(.+)", line)
        if match:
            category = next((label for prefix, label in WARNING_TYPES.items()
                             if match[1].startswith(prefix)), "autres")
            counts[category] += 1
    summary = ", ".join(f"{key} : {count}" for key, count in counts.items()) or "aucun"
    if log.endswith(b"[journal tronque a 4 Mio]\n"):
        summary += " (journal partiel)"
    return summary


def render(result: Result, log: bytes, project: str, branch: str, pr: str | None,
           secrets: set[str]) -> str:
    gate = result.gate if result.gate not in (None, "NONE") else "indisponible"
    lines = ["Analyse SonarQube soumise.", f"Traitement : {result.processing}",
             f"Quality Gate : {gate} (informatif)"]
    if result.problem:
        lines.append(f"Lecture distante : {result.problem}")
    lines.append("Nouveau code :")
    for label, key in zip(("Fiabilité", "Sécurité", "Maintenabilité"), RATINGS):
        value = result.measures.get(key)
        grade = "ABCDE"[int(value) - 1] if value is not None else "indisponible"
        lines.append(f"- {label} : {grade}")
    reviewed = result.measures.get(HOTSPOTS)
    rate = f"{reviewed:g} %" if reviewed is not None else "indisponible"
    lines.extend([f"- Points sensibles examinés : {rate}", "",
                  f"Avertissements du scanner : {warnings(log)}"])
    target = {"pullRequest": pr} if pr else {"branch": branch}
    query = urlencode({"id": project, **target})
    if not any(secret in value for secret in secrets for value in (project, branch, pr or "", query)):
        lines.append(f"Tableau de bord : https://sonarcloud.io/dashboard?{query}")
    return "\n".join(lines)
