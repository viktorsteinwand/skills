"""Tests for subagent_costs.py. Run: python3 -m unittest test_subagent_costs.py"""

import unittest

from subagent_costs import message_cost


class MessageCostTest(unittest.TestCase):
    def test_cache_write_without_split_counts_as_5_minute_cache(self):
        usage = {"cache_creation_input_tokens": 1_000_000}
        self.assertAlmostEqual(message_cost("claude-fable-5-2", usage), 10.00)

    def test_1_hour_cache_write_costs_twice_the_input_price(self):
        usage = {
            "cache_creation_input_tokens": 1_000_000,
            "cache_creation": {
                "ephemeral_5m_input_tokens": 0,
                "ephemeral_1h_input_tokens": 1_000_000,
            },
        }
        self.assertAlmostEqual(message_cost("claude-fable-5-2", usage), 16.00)

    def test_mixed_cache_write_prices_each_part(self):
        usage = {
            "cache_creation_input_tokens": 1_000_000,
            "cache_creation": {
                "ephemeral_5m_input_tokens": 500_000,
                "ephemeral_1h_input_tokens": 500_000,
            },
        }
        self.assertAlmostEqual(message_cost("claude-sonnet-5-5", usage), 1.25 + 2.00)

    def test_split_without_total_still_prices_each_part(self):
        usage = {"cache_creation": {"ephemeral_1h_input_tokens": 1_000_000}}
        self.assertAlmostEqual(message_cost("claude-opus-5-5", usage), 8.00)

    def test_input_read_and_output(self):
        usage = {
            "input_tokens": 1_000_000,
            "cache_read_input_tokens": 1_000_000,
            "output_tokens": 1_000_000,
        }
        self.assertAlmostEqual(message_cost("claude-opus-5-5", usage), 4.00 + 0.20 + 20.00)

    def test_haiku_prompt_above_100k_uses_long_prompt_prices(self):
        usage = {
            "cache_read_input_tokens": 200_000,
            "cache_creation_input_tokens": 1_000_000,
            "cache_creation": {"ephemeral_1h_input_tokens": 1_000_000},
        }
        self.assertAlmostEqual(message_cost("claude-haiku-5-5", usage), 0.2 * 0.05 + 1.00)


if __name__ == "__main__":
    unittest.main()
