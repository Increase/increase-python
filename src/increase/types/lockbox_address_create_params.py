# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["LockboxAddressCreateParams"]


class LockboxAddressCreateParams(TypedDict, total=False):
    description: str
    """The description you choose for the Lockbox Address."""

    state: Literal["TX", "CA", "GA", "FL", "DC", "IN", "NC"]
    """
    The two-letter United States Postal Service (USPS) abbreviation for the state
    the Lockbox Address should be located in.

    - `TX` - Texas
    - `CA` - California
    - `GA` - Georgia
    - `FL` - Florida
    - `DC` - District of Columbia
    - `IN` - Indiana
    - `NC` - North Carolina
    """
