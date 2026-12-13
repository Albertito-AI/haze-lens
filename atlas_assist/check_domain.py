import unittest

from domain import EXAMPLE, analyse


class ClockTests(unittest.TestCase):
    def test_distinct_clocks_timezones_and_milliseconds(self):
        result = analyse(EXAMPLE)
        self.assertEqual(result["event_minus_timestamp_seconds"],
                         {"observed_at": 1200, "provider_updated_at": 360, "captured_at": -300.5})
        self.assertFalse(result["review"])

    def test_unusable_event_suppresses_intervals(self):
        for value in ("2026-01-01T12:00:00", "2026-02-29T10:00:00Z", "2026-01-01T12:00:00+01:77"):
            result = analyse(dict(EXAMPLE, event_occurred_at=value))
            self.assertEqual(result["event_minus_timestamp_seconds"], {})
            self.assertTrue(result["review"])

    def test_inverted_order_and_missing_update(self):
        result = analyse({"observed_at": EXAMPLE["observed_at"],
                          "captured_at": "2025-12-31T10:00:00Z",
                          "event_occurred_at": "2026-01-02T00:00:00Z"})
        self.assertEqual(len(result["review"]), 2)
        self.assertNotIn("provider_updated_at", result["event_minus_timestamp_seconds"])
        self.assertEqual(result["event_minus_timestamp_seconds"]["observed_at"], 0)
