"""Errors of the reference check (SPDX-License-Identifier: LGPL-3.0-or-later)."""


class PilotUnavailable(Exception):
    """The pilot implementation could not be run."""


class DownloadError(Exception):
    """A download failed."""
