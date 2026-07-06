"""
exceptions.py

Defines custom exception classes used throughout the md2pdf
package.

Using custom exceptions makes error handling more expressive
and allows callers to distinguish configuration, parsing,
and rendering errors.
"""


class Md2PdfError(Exception):
    """
    Base exception for the md2pdf package.

    All custom exceptions should inherit from this class.
    """


class ConfigurationError(Md2PdfError):
    """
    Raised when an invalid configuration is supplied.
    """



