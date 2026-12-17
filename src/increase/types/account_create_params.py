# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict
from typing_extensions import Literal, Required, TypedDict

__all__ = ["AccountCreateParams"]


class AccountCreateParams(TypedDict, total=False):
    name: Required[str]
    """The name you choose for the Account."""

    entity_id: str
    """The identifier for the Entity that will own the Account."""

    funding: Literal["loan", "deposits"]
    """Whether the Account is funded by a loan or by deposits.

    - `loan` - An account funded by a loan. Before opening a loan account, contact
      support@increase.com to set up a loan program.
    - `deposits` - An account funded by deposits.
    """

    informational_entity_id: str
    """
    The identifier of an Entity that, while not owning the Account, is associated
    with its activity. This is generally the beneficiary of the funds.
    """

    loan: Dict[str, object]
    """The Loan that will fund the Account. Required if `funding` is `loan`."""

    program_id: str
    """The identifier for the Program that this Account falls under.

    Required if your Group operates more than one Program. List your
    [Programs](#programs) to find their identifiers.
    """
