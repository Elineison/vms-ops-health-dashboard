from dataclasses import replace
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient
from app.probes import ModuleProbe
from app import main


def healthy_probe():
    return ModuleProbe("synthetic", "test", "example", "online", 2, 2, 1, 100, 0, 0, 80, "ok")


class ProbeTests(unittest.TestCase):
    def test_quiet_healthy_is_not_failure(self):
        probe = healthy_probe()
        self.assertEqual(probe.issues(), [])
        self.assertEqual(probe.alert_silence()["status"], "quiet_but_healthy")

    def test_each_runtime_issue_requires_investigation(self):
        cases = [
            ({"state": "offline"}, "worker_offline"),
            ({"cameras_running": 1}, "camera_not_running"),
            ({"last_frame_age_p95_s": 21}, "stale_frames"),
            ({"inference_p95_ms": 951}, "slow_inference"),
            ({"alert_channel_state": "failed"}, "alert_channel_failed"),
        ]
        for fields, reason in cases:
            with self.subTest(reason=reason):
                probe = replace(healthy_probe(), **fields)
                self.assertIn(reason, [issue["reason"] for issue in probe.issues()])
                self.assertEqual(probe.alert_silence()["status"], "needs_probe")

    def test_recent_and_missing_history(self):
        self.assertEqual(replace(healthy_probe(), last_event_hours_ago=72).alert_silence()["status"], "recent_events")
        self.assertEqual(replace(healthy_probe(), last_event_hours_ago=None).alert_silence()["status"], "no_history")


class HealthAPITests(unittest.TestCase):
    def test_snapshot_aggregation_and_alert_channel(self):
        probes = [healthy_probe(), replace(healthy_probe(), name="second", alert_channel_state="failed")]
        with patch.object(main, "PROBES", probes), TestClient(main.app) as client:
            response = client.get("/api/operations/snapshot")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json()["state"], "CRITICAL")
            self.assertEqual(response.json()["cameras_expected"], 4)
            self.assertEqual(client.get("/api/health").json()["state"], "CRITICAL")
            self.assertEqual(client.get("/api/alerts/silence-check").json()["checks"][1]["status"], "needs_probe")

    def test_warning_and_metrics(self):
        with patch.object(main, "PROBES", [replace(healthy_probe(), cameras_running=1)]), TestClient(main.app) as client:
            self.assertEqual(client.get("/api/health").json()["state"], "DEGRADED")
            response = client.get("/metrics")
            self.assertEqual(response.status_code, 200)
            self.assertIn('vms_cameras_running{module="synthetic",domain="test",platform_family="example"} 1', response.text)
