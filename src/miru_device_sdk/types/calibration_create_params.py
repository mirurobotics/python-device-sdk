# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["CalibrationCreateParams", "Content"]


class CalibrationCreateParams(TypedDict, total=False):
    component: Required[str]
    """Slug of the component the calibrated unit belongs to, such as `arm`."""

    content: Required[Content]
    """The calibration's content, at most 1 MiB.

    The agent uploads it to Miru unchanged.
    """

    reported_by: str
    """
    Who reported the calibration, as the device knows them, such as
    `Benjamin Smidt`.
    """

    serial_number: str
    """Serial number of the physical unit that was calibrated, such as `SN-1234`."""


class Content(TypedDict, total=False):
    """The calibration's content, at most 1 MiB.

    The agent uploads it to Miru unchanged.
    """

    data: Required[str]
    """The content's values, serialized in `format`."""

    format: Required[Literal["json", "yaml", "jsonc", "xml", "csv", "text"]]
    """
    Serialization format of stored content, such as a config instance or
    calibration.
    """
