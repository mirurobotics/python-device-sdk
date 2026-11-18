# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["FileRule", "Source", "Retention", "Upload"]


class Source(BaseModel):
    glob: str
    """Absolute glob of the files to manage.

    Each `{name}` capture must be used in `upload.path` or `upload.bundle`.
    """

    stability_window_secs: int
    """
    Seconds a file's size and mtime must stay unchanged before it's eligible for
    upload.
    """


class Retention(BaseModel):
    """
    How a file rule deletes local files once they are stable, and uploaded if required.
    """

    ttl_secs: int
    """Seconds a file is kept after it becomes eligible for deletion.

    `0` deletes it immediately.
    """

    require_upload: Optional[bool] = None
    """Whether deletion waits for the upload to be confirmed.

    Present exactly when the rule has an `upload` block.
    """


class Upload(BaseModel):
    """Where matching files are uploaded."""

    bucket_id: str
    """ID of the bucket this rule uploads to."""

    bucket_name: str
    """Name of the bucket this rule uploads to."""

    path: str
    """
    Object-path template for the uploaded file, using variables such as
    `{device_id}` and `{upload_id}`.
    """

    timezone: Literal["utc", "device"]
    """
    Time zone for upload path time variables: `utc`, or `device` for the device's
    local time zone.
    """

    upload_collection_id: str
    """ID of the upload collection the resulting uploads are grouped into."""

    upload_collection_name: str
    """The name of the upload collection the resulting uploads are grouped into."""

    bundle: Optional[List[str]] = None
    """Names of `source.glob` captures whose values group uploads into bundles."""


class FileRule(BaseModel):
    """
    A file rule declares which files on a device Miru manages and whether to upload them, delete them, or both.
    """

    id: str
    """ID of the file rule."""

    created_at: datetime
    """Timestamp of when the file rule was created."""

    digest: str
    """The digest of the file rule.

    File rules are immutable and deduplicated by digest within a workspace.
    """

    name: str
    """Name of the file rule.

    Not unique, since each revision creates a new rule. Part of the rule's digest.
    """

    object: Literal["file_rule"]
    """The object type, which is always `file_rule`."""

    os: Literal["linux", "windows"]
    """An operating system family: `linux` or `windows`."""

    source: Source

    updated_at: datetime
    """Timestamp of when the file rule was last updated."""

    retention: Optional[Retention] = None
    """
    How a file rule deletes local files once they are stable, and uploaded if
    required.
    """

    upload: Optional[Upload] = None
    """Where matching files are uploaded."""
