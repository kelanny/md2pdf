"""
config.py

Defines configuration classes and default settings used by the
md2pdf package.

The configuration object centralizes options such as page size,
margins, fonts, colors, metadata, and other rendering settings.
This allows the converter and renderer to share a consistent
configuration throughout the document generation process.
"""

from __future__ import annotations

from dataclasses import dataclass

from .exceptions import ConfigurationError


DEFAULT_MARGIN = 72.0
DEFAULT_FONT_SIZE = 12.0
DEFAULT_FONT_NAME = "Helvetica"


@dataclass(frozen=True, slots=True)
class MarginConfig:
    """
    Represents the page margins for a document.

    All margin values are measured in points.

    Attributes:
        top: Top margin in points.
        bottom: Bottom margin in points.
        left: Left margin in points.
        right: Right margin in points.
    """

    top: float = DEFAULT_MARGIN
    bottom: float = DEFAULT_MARGIN
    left: float = DEFAULT_MARGIN
    right: float = DEFAULT_MARGIN

    def __post_init__(self) -> None:
        """
        Validate the margin values.

        Raises:
            ConfigurationError:
                If any margin is negative.
        """
        margins = {
            "top": self.top,
            "bottom": self.bottom,
            "left": self.left,
            "right": self.right,
        }

        for name, value in margins.items():
            if value < 0:
                raise ConfigurationError(
                    f"Margin '{name}' cannot be negative: {value}"
                    )
