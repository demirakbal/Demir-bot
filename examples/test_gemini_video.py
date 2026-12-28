"""Offline regression checks for the optional Gemini client. Run with Python 3.11+."""
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "plugins/demir-bot-pilot/skills/youtube-learning/gemini_video.py"
spec = importlib.util.spec_from_file_location("gemini_video", SCRIPT)
video = importlib.util.module_from_spec(spec)
spec.loader.exec_module(video)
URL = "https://www.youtube.com/watch?v=9hE5-98ZeCg"
ARGS = ["gemini_video.py", URL, "--start", "20", "--end", "30", "--fps", "5"]


class VisualLearningTests(unittest.TestCase):
    def setUp(self):
        mock = patch.object(video.http.client, "HTTPSConnection")
        self.addCleanup(mock.stop)
        self.https = mock.start()
        self.connection = self.https.return_value
        self.response = self.connection.getresponse.return_value
        self.response.status = 200

    def cli(self, *args, key=""):
        output = io.StringIO()
        with patch.object(sys, "argv", ARGS + list(args)), \
                patch.dict(os.environ, {"GEMINI_API_KEY": key}), \
                contextlib.redirect_stdout(output), contextlib.redirect_stderr(io.StringIO()):
            video.main()
        return json.loads(output.getvalue())

    def test_strip_tracking_and_playback_parameters(self):
        for url in [URL + "&t=40", "https://youtu.be/9hE5-98ZeCg?si=discard",
                    "https://youtube.com/shorts/9hE5-98ZeCg"]:
            self.assertEqual(video.canonical_url(url), URL)

    def test_invalid_sources(self):
        for url in ["file:///clip.mp4", "https://youtube.com.example.org/watch?v=9hE5-98ZeCg",
                    "https://youtu.be/short", URL + "&v=9hE5-98ZeCg"]:
            with self.subTest(url=url), self.assertRaises(ValueError):
                video.canonical_url(url)

    def test_sampling_bounds(self):
        for window in [(-1, 5, 1), (10, 10, 1), (0, 601, 1), (0, 4, 25),
                       (0, 400, 2), (0, 5, 0), (0, 1, float("nan"))]:
            with self.subTest(window=window), self.assertRaises(ValueError):
                video.prepare(URL, *window, "What changes?")

    def test_preview_stays_offline(self):
        result = self.cli(key="fixture")
        self.https.assert_not_called()
        self.assertTrue(result["preview_only"])
        part = result["body"]["contents"][0]["parts"][0]
        self.assertEqual(part["mediaProcessing"], "STATIC")
        self.assertEqual(part["videoMetadata"], {"startOffset": "20s", "endOffset": "30s", "fps": 5})
        self.assertNotIn("fixture", json.dumps(result))

    def test_missing_key_stops_before_request(self):
        with self.assertRaises(SystemExit):
            self.cli("--send-public")
        self.https.assert_not_called()

    def test_one_request_and_attributed_output(self):
        parts = [{"thought": True, "text": "skip"}, {"text": "A setting changes."}]
        self.response.read.return_value = json.dumps(
            {"candidates": [{"finishReason": "STOP", "content": {"parts": parts}}]})
        result = self.cli("--send-public", key="fixture")
        self.connection.request.assert_called_once()
        call = self.connection.request.call_args
        self.assertEqual(call.kwargs["headers"]["x-goog-api-key"], "fixture")
        self.assertNotIn("fixture", str(call.args) + str(call.kwargs["body"]) + str(result))
        self.assertEqual(result["provider_analysis"], "A setting changes.")
        self.assertEqual(result["source"], URL)

    def test_no_retry_or_partial_analysis(self):
        for status, body in [(429, "{}"), (200, "invalid"), (200, "{}"),
                             (200, '{"candidates":[{"finishReason":"MAX_TOKENS"}]}')]:
            self.connection.reset_mock()
            self.response.status = status
            self.response.read.return_value = body
            with self.subTest(status=status, body=body), self.assertRaises(SystemExit):
                self.cli("--send-public", key="fixture")
            self.connection.request.assert_called_once()


if __name__ == "__main__":
    unittest.main()
