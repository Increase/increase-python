# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["WireDrawdownRequest", "CreditorAddress", "DebtorAddress", "Refusal", "Submission"]


class CreditorAddress(BaseModel):
    """The creditor's address."""

    city: str
    """The city, district, town, or village of the address."""

    country: str
    """
    The two-letter
    [ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) code for
    the country of the address.
    """

    line1: str
    """The first line of the address."""

    line2: Optional[str] = None
    """The second line of the address."""

    postal_code: Optional[str] = None
    """The postal code of the address."""

    state: Optional[str] = None
    """The address state."""


class DebtorAddress(BaseModel):
    """The debtor's address."""

    city: str
    """The city, district, town, or village of the address."""

    country: str
    """
    The two-letter
    [ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) code for
    the country of the address.
    """

    line1: str
    """The first line of the address."""

    line2: Optional[str] = None
    """The second line of the address."""

    postal_code: Optional[str] = None
    """The postal code of the address."""

    state: Optional[str] = None
    """The address state."""


class Refusal(BaseModel):
    """
    If the debtor refuses the drawdown request, this will contain supplemental details.
    """

    refusal_reason_additional_information: Optional[str] = None
    """Additional information about the refusal provided by the debtor bank.

    This is typically present when the `refusal_reason_code` is `narrative`.
    """

    refusal_reason_code: Literal[
        "invalid_debtor_account_number",
        "transaction_forbidden",
        "unsuccessful_direct_debit",
        "inconsistent_with_end_customer",
        "narrative",
        "other",
    ]
    """The reason the wire drawdown request was refused as provided by the debtor bank.

    - `invalid_debtor_account_number` - The debtor's account number is invalid or
      missing. Corresponds to the Fedwire reason code `AC02`.
    - `transaction_forbidden` - The debtor account does not allow drawdown requests.
      Corresponds to the Fedwire reason code `AG01`.
    - `unsuccessful_direct_debit` - The debtor account cannot be debited for a
      generic reason. Corresponds to the Fedwire reason code `AG07`.
    - `inconsistent_with_end_customer` - The debtor's identification is inconsistent
      with the debtor account number. Corresponds to the Fedwire reason code `BE01`.
    - `narrative` - The reason is provided as narrative information in the
      additional information field. Corresponds to the Fedwire reason code `NARR`.
    - `other` - Some other error or issue has occurred.
    """

    refused_at: datetime
    """
    The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time at which
    the wire drawdown request was refused.
    """


class Submission(BaseModel):
    """
    After the drawdown request is submitted to Fedwire, this will contain supplemental details.
    """

    input_message_accountability_data: str
    """
    The input message accountability data (IMAD) uniquely identifying the submission
    with Fedwire.
    """


class WireDrawdownRequest(BaseModel):
    """Wire drawdown requests enable you to request that someone else send you a wire.

    Because there is nuance to making sure your counterparty's bank processes these correctly, we ask that you reach out to [support@increase.com](mailto:support@increase.com) to enable this feature so we can help you plan your integration. For more information, see our [Wire Drawdown Requests documentation](/documentation/wire-drawdown-requests).
    """

    id: str
    """The Wire drawdown request identifier."""

    account_id: str
    """
    The Account to which the debtor—the recipient of this request—is being requested
    to send funds.
    """

    account_number_id: str
    """
    The Account Number to which the debtor—the recipient of this request—is being
    requested to send funds.
    """

    amount: int
    """The amount being requested in cents."""

    created_at: datetime
    """
    The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time at which
    the wire drawdown request was created.
    """

    creditor_address: CreditorAddress
    """The creditor's address."""

    creditor_name: str
    """The creditor's name."""

    currency: str
    """
    The [ISO 4217](https://en.wikipedia.org/wiki/ISO_4217) code for the amount being
    requested. Will always be "USD".
    """

    debtor_account_number: str
    """The debtor's account number."""

    debtor_address: DebtorAddress
    """The debtor's address."""

    debtor_external_account_id: Optional[str] = None
    """The debtor's external account identifier."""

    debtor_name: str
    """The debtor's name."""

    debtor_routing_number: str
    """The debtor's routing number."""

    end_to_end_identification: Optional[str] = None
    """
    A free-form reference string set by the sender, to be mirrored back in the
    subsequent wire transfer.
    """

    fulfillment_inbound_wire_transfer_id: Optional[str] = None
    """
    If the recipient fulfills the drawdown request by sending funds, then this will
    be the identifier of the corresponding Inbound Wire Transfer.
    """

    idempotency_key: Optional[str] = None
    """The idempotency key you chose for this object.

    This value is unique across Increase and is used to ensure that a request is
    only processed once. Learn more about
    [idempotency](https://increase.com/documentation/idempotency-keys).
    """

    refusal: Optional[Refusal] = None
    """
    If the debtor refuses the drawdown request, this will contain supplemental
    details.
    """

    status: Literal["pending_submission", "pending_response", "fulfilled", "refused"]
    """The lifecycle status of the drawdown request.

    - `pending_submission` - The drawdown request is queued to be submitted to
      Fedwire.
    - `pending_response` - The drawdown request has been sent and the recipient
      should respond in some way.
    - `fulfilled` - The drawdown request has been fulfilled by the recipient.
    - `refused` - The drawdown request has been refused by the recipient.
    """

    submission: Optional[Submission] = None
    """
    After the drawdown request is submitted to Fedwire, this will contain
    supplemental details.
    """

    type: Literal["wire_drawdown_request"]
    """A constant representing the object's type.

    For this resource it will always be `wire_drawdown_request`.
    """

    unique_end_to_end_transaction_reference: Optional[str] = None
    """
    The unique end-to-end transaction reference
    ([UETR](https://www.swift.com/payments/what-unique-end-end-transaction-reference-uetr))
    of the drawdown request.
    """

    unstructured_remittance_information: str
    """Remittance information the debtor will see as part of the drawdown request."""

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, object] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> object: ...
    else:
        __pydantic_extra__: Dict[str, object]
