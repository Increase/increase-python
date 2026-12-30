# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["CardUpdateEncryptedPinParams"]


class CardUpdateEncryptedPinParams(TypedDict, total=False):
    encrypted_pin: Required[str]
    """
    The PIN, encrypted in your end user's browser with the Card PIN encryption
    library for this Card. Treat this as an opaque string.
    """
