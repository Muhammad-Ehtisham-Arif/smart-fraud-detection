import unittest
from datetime import datetime, timezone

from backend.app import ml_service, rule_engine


class ModelTimeTests(unittest.TestCase):
    def test_training_time_stays_within_dataset_range(self):
        self.assertEqual(ml_service.training_time_value(0), 0)
        self.assertEqual(ml_service.training_time_value(172_792), 172_792)
        self.assertEqual(ml_service.training_time_value(172_793), 0)


class RuleThresholdTests(unittest.TestCase):
    def setUp(self):
        rule_engine.recent_transactions.clear()

    def tearDown(self):
        rule_engine.recent_transactions.clear()

    def test_amount_rule_allows_non_extreme_anomalies(self):
        self.assertIsNone(rule_engine.check_high_amount(14.99 * 100, 100))
        self.assertIsNotNone(rule_engine.check_high_amount(15 * 100, 100))

    def test_velocity_rule_allows_simulated_bursts_but_flags_excess(self):
        now = datetime.now(timezone.utc)
        for _ in range(15):
            self.assertIsNone(rule_engine.check_velocity("test-account", now))

        self.assertIsNotNone(rule_engine.check_velocity("test-account", now))


if __name__ == "__main__":
    unittest.main()
