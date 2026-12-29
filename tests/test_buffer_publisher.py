"""Offline tests. Never call Buffer or open the user's queue."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import sqlite3
import importlib.util

SOURCE = Path(__file__).resolve().parents[1] / "examples/buffer_publisher.py"
spec = importlib.util.spec_from_file_location("buffer_publisher", SOURCE)
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)


class PublisherTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name) / "queue"
        self.db = app.open_queue(self.folder)
        self.addCleanup(self.db.close)
        self.job = app.draft(self.db, "sample", 'A "test"\npost', "addToQueue")
        self.raw = app.read(self.db, self.job)[0]
        fake = patch.object(app, "api", side_effect=AssertionError("Unexpected call"))
        self.api = fake.start()
        self.addCleanup(fake.stop)

    def test_duplicates(self):
        with self.assertRaises(sqlite3.IntegrityError):
            app.draft(self.db, "sample", 'A "test"\npost', "addToQueue")

    def test_mutation_and_single_submission(self):
        self.api.side_effect = None
        self.api.return_value = {"createPost": {"__typename": "PostActionSuccess",
                                                "post": {"id": "receipt"}}}
        app.dispatch(self.db, self.job, self.raw, "fake")
        self.assertEqual(app.read(self.db, self.job)[1:], ("accepted", "receipt"))
        with self.assertRaises(ValueError):
            app.dispatch(self.db, self.job, self.raw, "fake")
        self.api.assert_called_once()
        self.assertIn('mode: addToQueue', self.api.call_args.args[0])

    def test_edited_payload_cannot_use_old_approval(self):
        with self.assertRaises(ValueError):
            app.dispatch(self.db, self.job, self.raw.replace("sample", "other"), "fake")
        self.api.assert_not_called()

    def test_uncertain_job_stays_held_across_connections(self):
        self.api.side_effect = TimeoutError
        with self.assertRaises(TimeoutError):
            app.dispatch(self.db, self.job, self.raw, "fake")
        other = app.open_queue(self.folder)
        self.addCleanup(other.close)
        with self.assertRaises(ValueError):
            app.dispatch(other, self.job, self.raw, "fake")
        self.api.assert_called_once()
        app.transition(other, self.job, self.raw, "held", "accepted", "confirmed")
        self.assertEqual(app.read(self.db, self.job)[2], "confirmed")

    def test_cancelled_job(self):
        app.transition(self.db, self.job, self.raw, "draft", "cancelled")
        with self.assertRaises(ValueError):
            app.dispatch(self.db, self.job, self.raw, "fake")
        self.api.assert_not_called()

    def test_schedule(self):
        for date in (None, "2000-01-01T10:00:00Z", "2099-01-01T12:00:00"):
            with self.assertRaises(ValueError):
                app.draft(self.db, "sample", "x", "customScheduled", date)
        job = app.draft(self.db, "sample", "x", "customScheduled", "2099-01-01T12:00:00+02:00")
        self.assertIn("10:00:00Z", app.read(self.db, job)[0])

    def test_only_linkedin_channels(self):
        self.api.side_effect = [{"account": {"organizations": [{"id": "org"}]}},
                                {"channels": [{"service": "other"}, {"service": "linkedin",
                                               "id": "ok", "name": "Sample"}]}]
        self.assertEqual([c["id"] for c in app.channels("fake")], ["ok"])


if __name__ == "__main__":
    unittest.main()
