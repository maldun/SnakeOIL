"""Errors of the reference check (SPDX-License-Identifier: MPL-2.0)."""


class PilotUnavailable(Exception):
    """The pilot implementation could not be run."""


class DownloadError(Exception):
    """A download failed."""
