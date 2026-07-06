"""
Tests for configuration classes.
"""

import unittest

from md2pdf.config import MarginConfig
from md2pdf.exceptions import ConfigurationError


class TestMarginConfig(unittest.TestCase):
    """
    Tests for the MarginConfig class.
    """

    def test_default_margins(self) -> None:
        """
        Test that default margins are created correctly.
        """
        margin = MarginConfig()

        self.assertEqual(margin.top, 72.0)
        self.assertEqual(margin.bottom, 72.0)
        self.assertEqual(margin.left, 72.0)
        self.assertEqual(margin.right, 72.0)

    def test_accepts_float_values(self) -> None:
        """
        Test that floating-point margins are accepted.
        """
        margin = MarginConfig(top=36.5)

        self.assertEqual(margin.top, 36.5)

    def test_negative_left_margin_raises(self) -> None:
        """
        Test that a negative left margin raises an error.
        """
        with self.assertRaises(ConfigurationError):
            MarginConfig(left=-10)

    def test_negative_top_margin_raises(self) -> None:
        """
        Test that a negative top margin raises an error.
        """
        with self.assertRaises(ConfigurationError):
            MarginConfig(top=-5)
