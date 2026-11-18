# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["Deployment"]


class Deployment(BaseModel):
    id: str
    """ID of the deployment."""

    activity_status: Literal["drifted", "staged", "queued", "deployed", "removing", "archived"]
    """
    Last known activity state of the deployment: `drifted`, `staged`, `queued`,
    `deployed`, `removing` or `archived`.
    """

    created_at: datetime
    """Timestamp of when the deployment was created."""

    description: str
    """The description of the deployment."""

    device_id: str
    """ID of the device."""

    error_status: Literal["none", "failed", "retrying"]
    """
    Last known error state of the deployment: `none`, `retrying` while the agent
    retries, or `failed`.
    """

    object: Literal["deployment"]
    """The object type, which is always `deployment`."""

    release_id: str
    """ID of the release."""

    status: Literal["drifted", "staged", "queued", "deployed", "removing", "archived", "failed", "retrying"]
    """
    Combined deployment status: the error status when there is an error, otherwise
    the activity status.
    """

    target_status: Literal["staged", "deployed", "archived"]
    """Desired state of the deployment: `staged`, `deployed` or `archived`."""
