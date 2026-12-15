import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "webapp/scripts/quality"))
import sonar_result as sonar


def task(status="SUCCESS", **fields):
    return {"task": {"id": "T", "componentKey": "project", "type": "REPORT",
                     "status": status, "analysisId": "A", **fields}}


class AnalysisResult(unittest.TestCase):
    def setUp(self):
        transport = patch.object(sonar, "HTTPSConnection")
        self.connect = transport.start()
        self.addCleanup(transport.stop)
        self.client = self.connect.return_value
        self.response = self.client.getresponse.return_value
        self.response.status = 200

    def read(self, *responses, identifier="T"):
        self.response.read.side_effect = [json.dumps(item).encode() for item in responses]
        return sonar.follow(identifier, "project", "private-token")

    @patch.object(sonar.time, "sleep")
    def test_wait_then_rejected_gate_and_partial_measures(self, sleep):
        result = self.read(task("PENDING"), task("IN_PROGRESS"), task(), {
            "projectStatus": {"status": "ERROR", "conditions": [
                {"metricKey": sonar.HOTSPOTS, "actualValue": "0"},
                {"metricKey": sonar.RATINGS[0], "actualValue": "2.0"},
                {"metricKey": sonar.RATINGS[1], "actualValue": "6"},
                {"metricKey": sonar.RATINGS[2]},
            ]}})
        self.assertEqual([call.args for call in sleep.call_args_list], [(5,), (5,)])
        self.assertEqual(result, sonar.Result("SUCCESS", "ERROR", {sonar.HOTSPOTS: 0, sonar.RATINGS[0]: 2}))

    def test_two_submissions_on_same_project_never_use_latest_gate(self):
        for identifier, analysis, verdict in (("T", "older", "ERROR"), ("U", "newer", "OK")):
            result = self.read(task(id=identifier, analysisId=analysis),
                               {"projectStatus": {"status": verdict}}, identifier=identifier)
            self.assertEqual(result.gate, verdict)
            calls = self.client.request.call_args_list[-2:]
            self.assertEqual([call.args[1] for call in calls], [
                f"/api/ce/task?id={identifier}", f"/api/qualitygates/project_status?analysisId={analysis}"])
            self.assertNotIn("private-token", repr(result))

    def test_terminal_or_unrelated_task_never_reads_gate(self):
        for status in ("FAILED", "CANCELED"):
            self.assertEqual(self.read(task(status)), sonar.Result(status))
        for item in (task(id="other"), task(componentKey="other"), task(type="OTHER"),
                     task(analysisId="A&branch=main"), {}, task("unexpected")):
            self.assertEqual(self.read(item).problem, "réponse invalide")
        self.assertEqual(self.connect.call_count, 8)

    def test_no_request_for_invalid_task(self):
        self.assertIsNone(self.read(identifier="https://other.invalid").gate)
        self.connect.assert_not_called()

    def test_access_denied_redirect_and_bad_json(self):
        for status in (401, 403, 302):
            self.response.status = status
            result = self.read()
            self.assertEqual(result.problem, "accès refusé" if status != 302 else "service indisponible")
        self.assertEqual(self.connect.call_count, 3)
        self.assertTrue(all(call.args == ("sonarcloud.io",) for call in self.connect.call_args_list))
        self.response.status = 200
        self.response.read.side_effect = [b"private-token"]
        self.assertEqual(sonar.follow("T", "project", "private-token").problem, "réponse invalide")

    @patch.object(sonar.time, "sleep")
    @patch.object(sonar.time, "monotonic", side_effect=[0, 0, 118, 120])
    def test_request_time_counts_against_deadline(self, clock, sleep):
        self.assertEqual(self.read(task("PENDING")).problem, "délai dépassé")
        sleep.assert_called_once_with(2)
        self.connect.assert_called_once_with("sonarcloud.io", timeout=120)

    @patch.object(sonar.time, "monotonic", side_effect=[0, 0, 119, 121])
    def test_late_gate_not_accepted(self, clock):
        result = self.read(task(), {"projectStatus": {"status": "OK"}})
        self.assertEqual(result, sonar.Result("SUCCESS", problem="délai dépassé"))
        self.connect.assert_called_with("sonarcloud.io", timeout=1)
