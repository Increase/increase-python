# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["FednowTransferCreateParams", "CreditorAddress", "DebtorAddress"]


class FednowTransferCreateParams(TypedDict, total=False):
    amount: Required[int]
    """The amount, in minor units, to send to the creditor."""

    creditor_name: Required[str]
    """The creditor's name."""

    debtor_name: Required[str]
    """The debtor's name."""

    source_account_number_id: Required[str]
    """The Account Number to include in the transfer as the debtor's account number."""

    unstructured_remittance_information: Required[str]
    """Unstructured remittance information to include in the transfer."""

    account_number: str
    """The creditor's account number."""

    creditor_address: CreditorAddress
    """The creditor's address."""

    debtor_address: DebtorAddress
    """The debtor's address."""

    external_account_id: str
    """The ID of an External Account to initiate a transfer to.

    If this parameter is provided, `account_number` and `routing_number` must be
    absent.
    """

    require_approval: bool
    """Whether the transfer requires explicit approval via the dashboard or API."""

    routing_number: str
    """The creditor's bank account routing number."""


class CreditorAddress(TypedDict, total=False):
    """The creditor's address."""

    city: Required[str]
    """The city, district, town, or village of the address."""

    country: Required[str]
    """The ISO 3166, Alpha-2 country code.

    Defaults to `US`.
    """

    postal_code: Required[str]
    """The postal code of the address.

    For an address in the US, the 5 or 9-digit ZIP code.
    """

    state: Required[str]
    """The state, province, or other subdivision of the address.

    For an address in the US, the two-letter state code.
    """

    line1: str
    """The first line of the address. This is usually the street number and street."""


class DebtorAddress(TypedDict, total=False):
    """The debtor's address."""

    city: Required[str]
    """The city, district, town, or village of the address."""

    country: Required[str]
    """The ISO 3166, Alpha-2 country code.

    Defaults to `US`.
    """

    postal_code: Required[str]
    """The postal code of the address.

    For an address in the US, the 5 or 9-digit ZIP code.
    """

    state: Required[str]
    """The state, province, or other subdivision of the address.

    For an address in the US, the two-letter state code.
    """

    line1: str
    """The first line of the address. This is usually the street number and street."""
