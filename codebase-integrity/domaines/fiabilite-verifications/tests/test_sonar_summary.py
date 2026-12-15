import contextlib
import io
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "webapp/scripts/quality"))
import sonar_run
from sonar_result import HOTSPOTS, RATINGS, Result
from sonar_summary import render


class Summary(unittest.TestCase):
    def test_grades_zero_and_untrusted_log(self):
        log = b"19:55:10.252 WARN  Failed to publish the sensor cache: secret\nWARN ::error::\nWARN <img>\n"
        result = Result("SUCCESS", "ERROR", {**dict(zip(RATINGS, (1, 3, 5))), HOTSPOTS: 0})
        message = render(result, log, "project", "feature/name", None, {"secret"})
        for value in ("Fiabilité : A", "Sécurité : C", "Maintenabilité : E", "examinés : 0 %",
                      "cache : 1", "autres : 2", "branch=feature%2Fname"):
            self.assertIn(value, message)
        for value in ("secret", "::error::", "<img>"):
            self.assertNotIn(value, message)

    def test_no_fallback_or_sensitive_link(self):
        message = render(Result("FAILED"), b"", "secret", "develop", None, {"secret"})
        self.assertIn("Traitement : FAILED", message)
        self.assertEqual(message.count("indisponible"), 5)
        self.assertNotIn("https:", message)

    def test_github_matches_terminal_and_remote_status_never_blocks(self):
        env = dict(GITHUB_EVENT_NAME="push", GITHUB_REF_NAME="develop", SONAR_TOKEN="secret",
                   SONAR_ORGANIZATION="org", SONAR_PROJECT_KEY="project")
        for remote in (Result("SUCCESS", "OK"), Result("SUCCESS", "ERROR"),
                       Result("UNKNOWN", problem="délai dépassé"), Result("FAILED"),
                       Result("SUCCESS", problem="accès refusé")):
            message = render(remote, b"", "project", "develop", None, {"secret"})
            with self.subTest(remote=remote), tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / "summary"
                with patch.dict(os.environ, dict(env, GITHUB_STEP_SUMMARY=str(path)), clear=True), \
                     patch.object(sonar_run, "run", return_value=sonar_run.Scan(True, message)), \
                     contextlib.redirect_stdout(io.StringIO()) as terminal:
                    self.assertEqual(sonar_run.main(), 0)
                    self.assertEqual(path.read_text().replace("  \n", "\n"), terminal.getvalue())
                    self.assertIn(remote.problem or remote.gate or remote.processing, path.read_text())

    def test_skipped_workflow_reports_fixed_reasons(self):
        workflow = (ROOT / ".github/workflows/sonarqube.yml").read_text()
        for reason in ("sélection refusée", "token absent", "outils d’isolation indisponibles",
                       "installation du scanner impossible", "journal privé", "contexte de PR non fiable"):
            self.assertIn("GITHUB_STEP_SUMMARY", next(line for line in workflow.splitlines() if reason in line))
        self.assertIn("github.event.pull_request.head.repo.full_name == github.repository", workflow)
        self.assertIn("github.event.pull_request.user.login != 'dependabot[bot]'", workflow)
