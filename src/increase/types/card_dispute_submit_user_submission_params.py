# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from datetime import date
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = [
    "CardDisputeSubmitUserSubmissionParams",
    "AttachmentFile",
    "Visa",
    "VisaChargeback",
    "VisaChargebackAuthorization",
    "VisaChargebackConsumerCanceledMerchandise",
    "VisaChargebackConsumerCanceledMerchandiseCardholderCancellation",
    "VisaChargebackConsumerCanceledMerchandiseNotReturned",
    "VisaChargebackConsumerCanceledMerchandiseReturnAttempted",
    "VisaChargebackConsumerCanceledMerchandiseReturned",
    "VisaChargebackConsumerCanceledRecurringTransaction",
    "VisaChargebackConsumerCanceledRecurringTransactionMerchantContactMethods",
    "VisaChargebackConsumerCanceledServices",
    "VisaChargebackConsumerCanceledServicesCardholderCancellation",
    "VisaChargebackConsumerCanceledServicesGuaranteedReservation",
    "VisaChargebackConsumerCanceledServicesOther",
    "VisaChargebackConsumerCanceledServicesTimeshare",
    "VisaChargebackConsumerCounterfeitMerchandise",
    "VisaChargebackConsumerCreditNotProcessed",
    "VisaChargebackConsumerDamagedOrDefectiveMerchandise",
    "VisaChargebackConsumerDamagedOrDefectiveMerchandiseNotReturned",
    "VisaChargebackConsumerDamagedOrDefectiveMerchandiseReturnAttempted",
    "VisaChargebackConsumerDamagedOrDefectiveMerchandiseReturned",
    "VisaChargebackConsumerMerchandiseMisrepresentation",
    "VisaChargebackConsumerMerchandiseMisrepresentationNotReturned",
    "VisaChargebackConsumerMerchandiseMisrepresentationReturnAttempted",
    "VisaChargebackConsumerMerchandiseMisrepresentationReturned",
    "VisaChargebackConsumerMerchandiseNotAsDescribed",
    "VisaChargebackConsumerMerchandiseNotAsDescribedReturnAttempted",
    "VisaChargebackConsumerMerchandiseNotAsDescribedReturned",
    "VisaChargebackConsumerMerchandiseNotReceived",
    "VisaChargebackConsumerMerchandiseNotReceivedCardholderCancellationPriorToExpectedReceipt",
    "VisaChargebackConsumerMerchandiseNotReceivedDelayed",
    "VisaChargebackConsumerMerchandiseNotReceivedDelayedNotReturned",
    "VisaChargebackConsumerMerchandiseNotReceivedDelayedReturnAttempted",
    "VisaChargebackConsumerMerchandiseNotReceivedDelayedReturned",
    "VisaChargebackConsumerMerchandiseNotReceivedDeliveredToWrongLocation",
    "VisaChargebackConsumerMerchandiseNotReceivedMerchantCancellation",
    "VisaChargebackConsumerMerchandiseNotReceivedNeverDelivered",
    "VisaChargebackConsumerMerchandiseNotReceivedNoCancellation",
    "VisaChargebackConsumerNonReceiptOfCash",
    "VisaChargebackConsumerOriginalCreditTransactionNotAccepted",
    "VisaChargebackConsumerQualityMerchandise",
    "VisaChargebackConsumerQualityMerchandiseNotReturned",
    "VisaChargebackConsumerQualityMerchandiseOngoingNegotiations",
    "VisaChargebackConsumerQualityMerchandiseReturnAttempted",
    "VisaChargebackConsumerQualityMerchandiseReturned",
    "VisaChargebackConsumerQualityServices",
    "VisaChargebackConsumerQualityServicesCardholderCancellation",
    "VisaChargebackConsumerQualityServicesOngoingNegotiations",
    "VisaChargebackConsumerServicesMisrepresentation",
    "VisaChargebackConsumerServicesMisrepresentationCardholderCancellation",
    "VisaChargebackConsumerServicesNotAsDescribed",
    "VisaChargebackConsumerServicesNotAsDescribedCardholderCancellation",
    "VisaChargebackConsumerServicesNotReceived",
    "VisaChargebackConsumerServicesNotReceivedCardholderCancellationPriorToExpectedReceipt",
    "VisaChargebackConsumerServicesNotReceivedMerchantCancellation",
    "VisaChargebackConsumerServicesNotReceivedNoCancellation",
    "VisaChargebackFraud",
    "VisaChargebackProcessingError",
    "VisaChargebackProcessingErrorDuplicateTransaction",
    "VisaChargebackProcessingErrorIncorrectAmount",
    "VisaChargebackProcessingErrorPaidByOtherMeans",
    "VisaMerchantPrearbitrationDecline",
    "VisaUserPrearbitration",
    "VisaUserPrearbitrationCategoryChange",
]


class CardDisputeSubmitUserSubmissionParams(TypedDict, total=False):
    network: Required[Literal["visa"]]
    """The network of the Card Dispute.

    Details specific to the network are required under the sub-object with the same
    identifier as the network.

    - `visa` - Visa
    """

    amount: int
    """
    The adjusted monetary amount of the part of the transaction that is being
    disputed. This is optional and will default to the most recent amount provided.
    If provided, the amount must be less than or equal to the amount of the
    transaction.
    """

    attachment_files: Iterable[AttachmentFile]
    """The files to be attached to the user submission.

    Up to 10 files can be provided.
    """

    explanation: str
    """
    The free-form explanation provided to Increase to provide more context for the
    user submission. This field is not sent directly to the card networks.
    """

    visa: Visa
    """The Visa-specific parameters for the dispute.

    Required if and only if `network` is `visa`.
    """


class AttachmentFile(TypedDict, total=False):
    file_id: Required[str]
    """The ID of the file to be attached.

    The file must have a `purpose` of `card_dispute_attachment`.
    """


class VisaChargebackAuthorization(TypedDict, total=False):
    """Authorization. Required if and only if `category` is `authorization`."""

    account_status: Required[Literal["account_closed", "credit_problem", "fraud"]]
    """Account status.

    - `account_closed` - Account closed.
    - `credit_problem` - Credit problem.
    - `fraud` - Fraud.
    """


class VisaChargebackConsumerCanceledMerchandiseCardholderCancellation(TypedDict, total=False):
    """Cardholder cancellation."""

    canceled_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Canceled at."""

    canceled_prior_to_ship_date: Required[Literal["canceled_prior_to_ship_date", "not_canceled_prior_to_ship_date"]]
    """Canceled prior to ship date.

    - `canceled_prior_to_ship_date` - Canceled prior to ship date.
    - `not_canceled_prior_to_ship_date` - Not canceled prior to ship date.
    """

    cancellation_policy_provided: Required[Literal["not_provided", "provided"]]
    """Cancellation policy provided.

    - `not_provided` - Not provided.
    - `provided` - Provided.
    """

    reason: Required[str]
    """Reason."""


class VisaChargebackConsumerCanceledMerchandiseNotReturned(TypedDict, total=False):
    """Not returned. Required if and only if `return_outcome` is `not_returned`."""

    pass


class VisaChargebackConsumerCanceledMerchandiseReturnAttempted(TypedDict, total=False):
    """Return attempted.

    Required if and only if `return_outcome` is `return_attempted`.
    """

    attempt_explanation: Required[str]
    """Attempt explanation."""

    attempt_reason: Required[
        Literal[
            "merchant_not_responding",
            "no_return_authorization_provided",
            "no_return_instructions",
            "requested_not_to_return",
            "return_not_accepted",
        ]
    ]
    """Attempt reason.

    - `merchant_not_responding` - Merchant not responding.
    - `no_return_authorization_provided` - No return authorization provided.
    - `no_return_instructions` - No return instructions.
    - `requested_not_to_return` - Requested not to return.
    - `return_not_accepted` - Return not accepted.
    """

    attempted_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Attempted at."""

    merchandise_disposition: Required[str]
    """Merchandise disposition."""


class VisaChargebackConsumerCanceledMerchandiseReturned(TypedDict, total=False):
    """Returned. Required if and only if `return_outcome` is `returned`."""

    return_method: Required[Literal["dhl", "face_to_face", "fedex", "other", "postal_service", "ups"]]
    """Return method.

    - `dhl` - DHL.
    - `face_to_face` - Face-to-face.
    - `fedex` - FedEx.
    - `other` - Other.
    - `postal_service` - Postal service.
    - `ups` - UPS.
    """

    returned_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Returned at."""

    merchant_received_return_at: Annotated[Union[str, date], PropertyInfo(format="iso8601")]
    """Merchant received return at."""

    other_explanation: str
    """Other explanation. Required if and only if the return method is `other`."""

    tracking_number: str
    """Tracking number."""


class VisaChargebackConsumerCanceledMerchandise(TypedDict, total=False):
    """Canceled merchandise.

    Required if and only if `category` is `consumer_canceled_merchandise`.
    """

    merchant_resolution_attempted: Required[Literal["attempted", "prohibited_by_local_law"]]
    """Merchant resolution attempted.

    - `attempted` - Attempted.
    - `prohibited_by_local_law` - Prohibited by local law.
    """

    purchase_explanation: Required[str]
    """Purchase explanation."""

    received_or_expected_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Received or expected at."""

    return_outcome: Required[Literal["not_returned", "returned", "return_attempted"]]
    """Return outcome.

    - `not_returned` - Not returned.
    - `returned` - Returned.
    - `return_attempted` - Return attempted.
    """

    cardholder_cancellation: VisaChargebackConsumerCanceledMerchandiseCardholderCancellation
    """Cardholder cancellation."""

    not_returned: VisaChargebackConsumerCanceledMerchandiseNotReturned
    """Not returned. Required if and only if `return_outcome` is `not_returned`."""

    return_attempted: VisaChargebackConsumerCanceledMerchandiseReturnAttempted
    """Return attempted.

    Required if and only if `return_outcome` is `return_attempted`.
    """

    returned: VisaChargebackConsumerCanceledMerchandiseReturned
    """Returned. Required if and only if `return_outcome` is `returned`."""


class VisaChargebackConsumerCanceledRecurringTransactionMerchantContactMethods(TypedDict, total=False):
    """Merchant contact methods."""

    application_name: str
    """Application name."""

    call_center_phone_number: str
    """Call center phone number."""

    email_address: str
    """Email address."""

    in_person_address: str
    """In person address."""

    mailing_address: str
    """Mailing address."""

    text_phone_number: str
    """Text phone number."""


class VisaChargebackConsumerCanceledRecurringTransaction(TypedDict, total=False):
    """Canceled recurring transaction.

    Required if and only if `category` is `consumer_canceled_recurring_transaction`.
    """

    cancellation_target: Required[Literal["account", "transaction"]]
    """Cancellation target.

    - `account` - Account.
    - `transaction` - Transaction.
    """

    merchant_contact_methods: Required[VisaChargebackConsumerCanceledRecurringTransactionMerchantContactMethods]
    """Merchant contact methods."""

    transaction_or_account_canceled_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Transaction or account canceled at."""

    other_form_of_payment_explanation: str
    """Other form of payment explanation."""


class VisaChargebackConsumerCanceledServicesCardholderCancellation(TypedDict, total=False):
    """Cardholder cancellation."""

    canceled_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Canceled at."""

    cancellation_policy_provided: Required[Literal["not_provided", "provided"]]
    """Cancellation policy provided.

    - `not_provided` - Not provided.
    - `provided` - Provided.
    """

    reason: Required[str]
    """Reason."""


class VisaChargebackConsumerCanceledServicesGuaranteedReservation(TypedDict, total=False):
    """Guaranteed reservation explanation.

    Required if and only if `service_type` is `guaranteed_reservation`.
    """

    explanation: Required[
        Literal[
            "cardholder_canceled_prior_to_service",
            "cardholder_cancellation_attempt_within_24_hours_of_confirmation",
            "merchant_billed_no_show",
        ]
    ]
    """Explanation.

    - `cardholder_canceled_prior_to_service` - Cardholder canceled prior to service.
    - `cardholder_cancellation_attempt_within_24_hours_of_confirmation` - Cardholder
      cancellation attempt within 24 hours of confirmation.
    - `merchant_billed_no_show` - Merchant billed for no-show.
    """


class VisaChargebackConsumerCanceledServicesOther(TypedDict, total=False):
    """Other service type explanation.

    Required if and only if `service_type` is `other`.
    """

    pass


class VisaChargebackConsumerCanceledServicesTimeshare(TypedDict, total=False):
    """Timeshare explanation. Required if and only if `service_type` is `timeshare`."""

    pass


class VisaChargebackConsumerCanceledServices(TypedDict, total=False):
    """Canceled services.

    Required if and only if `category` is `consumer_canceled_services`.
    """

    cardholder_cancellation: Required[VisaChargebackConsumerCanceledServicesCardholderCancellation]
    """Cardholder cancellation."""

    contracted_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Contracted at."""

    merchant_resolution_attempted: Required[Literal["attempted", "prohibited_by_local_law"]]
    """Merchant resolution attempted.

    - `attempted` - Attempted.
    - `prohibited_by_local_law` - Prohibited by local law.
    """

    purchase_explanation: Required[str]
    """Purchase explanation."""

    service_type: Required[Literal["guaranteed_reservation", "other", "timeshare"]]
    """Service type.

    - `guaranteed_reservation` - Guaranteed reservation.
    - `other` - Other.
    - `timeshare` - Timeshare.
    """

    guaranteed_reservation: VisaChargebackConsumerCanceledServicesGuaranteedReservation
    """Guaranteed reservation explanation.

    Required if and only if `service_type` is `guaranteed_reservation`.
    """

    other: VisaChargebackConsumerCanceledServicesOther
    """Other service type explanation.

    Required if and only if `service_type` is `other`.
    """

    timeshare: VisaChargebackConsumerCanceledServicesTimeshare
    """Timeshare explanation. Required if and only if `service_type` is `timeshare`."""


class VisaChargebackConsumerCounterfeitMerchandise(TypedDict, total=False):
    """Counterfeit merchandise.

    Required if and only if `category` is `consumer_counterfeit_merchandise`.
    """

    counterfeit_explanation: Required[str]
    """Counterfeit explanation."""

    disposition_explanation: Required[str]
    """Disposition explanation."""

    order_explanation: Required[str]
    """Order explanation."""

    received_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Received at."""


class VisaChargebackConsumerCreditNotProcessed(TypedDict, total=False):
    """Credit not processed.

    Required if and only if `category` is `consumer_credit_not_processed`.
    """

    canceled_or_returned_at: Annotated[Union[str, date], PropertyInfo(format="iso8601")]
    """Canceled or returned at."""

    credit_expected_at: Annotated[Union[str, date], PropertyInfo(format="iso8601")]
    """Credit expected at."""


class VisaChargebackConsumerDamagedOrDefectiveMerchandiseNotReturned(TypedDict, total=False):
    """Not returned. Required if and only if `return_outcome` is `not_returned`."""

    pass


class VisaChargebackConsumerDamagedOrDefectiveMerchandiseReturnAttempted(TypedDict, total=False):
    """Return attempted.

    Required if and only if `return_outcome` is `return_attempted`.
    """

    attempt_explanation: Required[str]
    """Attempt explanation."""

    attempt_reason: Required[
        Literal[
            "merchant_not_responding",
            "no_return_authorization_provided",
            "no_return_instructions",
            "requested_not_to_return",
            "return_not_accepted",
        ]
    ]
    """Attempt reason.

    - `merchant_not_responding` - Merchant not responding.
    - `no_return_authorization_provided` - No return authorization provided.
    - `no_return_instructions` - No return instructions.
    - `requested_not_to_return` - Requested not to return.
    - `return_not_accepted` - Return not accepted.
    """

    attempted_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Attempted at."""

    merchandise_disposition: Required[str]
    """Merchandise disposition."""


class VisaChargebackConsumerDamagedOrDefectiveMerchandiseReturned(TypedDict, total=False):
    """Returned. Required if and only if `return_outcome` is `returned`."""

    return_method: Required[Literal["dhl", "face_to_face", "fedex", "other", "postal_service", "ups"]]
    """Return method.

    - `dhl` - DHL.
    - `face_to_face` - Face-to-face.
    - `fedex` - FedEx.
    - `other` - Other.
    - `postal_service` - Postal service.
    - `ups` - UPS.
    """

    returned_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Returned at."""

    merchant_received_return_at: Annotated[Union[str, date], PropertyInfo(format="iso8601")]
    """Merchant received return at."""

    other_explanation: str
    """Other explanation. Required if and only if the return method is `other`."""

    tracking_number: str
    """Tracking number."""


class VisaChargebackConsumerDamagedOrDefectiveMerchandise(TypedDict, total=False):
    """Damaged or defective merchandise.

    Required if and only if `category` is `consumer_damaged_or_defective_merchandise`.
    """

    merchant_resolution_attempted: Required[Literal["attempted", "prohibited_by_local_law"]]
    """Merchant resolution attempted.

    - `attempted` - Attempted.
    - `prohibited_by_local_law` - Prohibited by local law.
    """

    order_and_issue_explanation: Required[str]
    """Order and issue explanation."""

    received_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Received at."""

    return_outcome: Required[Literal["not_returned", "returned", "return_attempted"]]
    """Return outcome.

    - `not_returned` - Not returned.
    - `returned` - Returned.
    - `return_attempted` - Return attempted.
    """

    not_returned: VisaChargebackConsumerDamagedOrDefectiveMerchandiseNotReturned
    """Not returned. Required if and only if `return_outcome` is `not_returned`."""

    return_attempted: VisaChargebackConsumerDamagedOrDefectiveMerchandiseReturnAttempted
    """Return attempted.

    Required if and only if `return_outcome` is `return_attempted`.
    """

    returned: VisaChargebackConsumerDamagedOrDefectiveMerchandiseReturned
    """Returned. Required if and only if `return_outcome` is `returned`."""


class VisaChargebackConsumerMerchandiseMisrepresentationNotReturned(TypedDict, total=False):
    """Not returned. Required if and only if `return_outcome` is `not_returned`."""

    pass


class VisaChargebackConsumerMerchandiseMisrepresentationReturnAttempted(TypedDict, total=False):
    """Return attempted.

    Required if and only if `return_outcome` is `return_attempted`.
    """

    attempt_explanation: Required[str]
    """Attempt explanation."""

    attempt_reason: Required[
        Literal[
            "merchant_not_responding",
            "no_return_authorization_provided",
            "no_return_instructions",
            "requested_not_to_return",
            "return_not_accepted",
        ]
    ]
    """Attempt reason.

    - `merchant_not_responding` - Merchant not responding.
    - `no_return_authorization_provided` - No return authorization provided.
    - `no_return_instructions` - No return instructions.
    - `requested_not_to_return` - Requested not to return.
    - `return_not_accepted` - Return not accepted.
    """

    attempted_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Attempted at."""

    merchandise_disposition: Required[str]
    """Merchandise disposition."""


class VisaChargebackConsumerMerchandiseMisrepresentationReturned(TypedDict, total=False):
    """Returned. Required if and only if `return_outcome` is `returned`."""

    return_method: Required[Literal["dhl", "face_to_face", "fedex", "other", "postal_service", "ups"]]
    """Return method.

    - `dhl` - DHL.
    - `face_to_face` - Face-to-face.
    - `fedex` - FedEx.
    - `other` - Other.
    - `postal_service` - Postal service.
    - `ups` - UPS.
    """

    returned_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Returned at."""

    merchant_received_return_at: Annotated[Union[str, date], PropertyInfo(format="iso8601")]
    """Merchant received return at."""

    other_explanation: str
    """Other explanation. Required if and only if the return method is `other`."""

    tracking_number: str
    """Tracking number."""


class VisaChargebackConsumerMerchandiseMisrepresentation(TypedDict, total=False):
    """Merchandise misrepresentation.

    Required if and only if `category` is `consumer_merchandise_misrepresentation`.
    """

    merchant_resolution_attempted: Required[Literal["attempted", "prohibited_by_local_law"]]
    """Merchant resolution attempted.

    - `attempted` - Attempted.
    - `prohibited_by_local_law` - Prohibited by local law.
    """

    misrepresentation_explanation: Required[str]
    """Misrepresentation explanation."""

    purchase_explanation: Required[str]
    """Purchase explanation."""

    received_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Received at."""

    return_outcome: Required[Literal["not_returned", "returned", "return_attempted"]]
    """Return outcome.

    - `not_returned` - Not returned.
    - `returned` - Returned.
    - `return_attempted` - Return attempted.
    """

    not_returned: VisaChargebackConsumerMerchandiseMisrepresentationNotReturned
    """Not returned. Required if and only if `return_outcome` is `not_returned`."""

    return_attempted: VisaChargebackConsumerMerchandiseMisrepresentationReturnAttempted
    """Return attempted.

    Required if and only if `return_outcome` is `return_attempted`.
    """

    returned: VisaChargebackConsumerMerchandiseMisrepresentationReturned
    """Returned. Required if and only if `return_outcome` is `returned`."""


class VisaChargebackConsumerMerchandiseNotAsDescribedReturnAttempted(TypedDict, total=False):
    """Return attempted.

    Required if and only if `return_outcome` is `return_attempted`.
    """

    attempt_explanation: Required[str]
    """Attempt explanation."""

    attempt_reason: Required[
        Literal[
            "merchant_not_responding",
            "no_return_authorization_provided",
            "no_return_instructions",
            "requested_not_to_return",
            "return_not_accepted",
        ]
    ]
    """Attempt reason.

    - `merchant_not_responding` - Merchant not responding.
    - `no_return_authorization_provided` - No return authorization provided.
    - `no_return_instructions` - No return instructions.
    - `requested_not_to_return` - Requested not to return.
    - `return_not_accepted` - Return not accepted.
    """

    attempted_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Attempted at."""

    merchandise_disposition: Required[str]
    """Merchandise disposition."""


class VisaChargebackConsumerMerchandiseNotAsDescribedReturned(TypedDict, total=False):
    """Returned. Required if and only if `return_outcome` is `returned`."""

    return_method: Required[Literal["dhl", "face_to_face", "fedex", "other", "postal_service", "ups"]]
    """Return method.

    - `dhl` - DHL.
    - `face_to_face` - Face-to-face.
    - `fedex` - FedEx.
    - `other` - Other.
    - `postal_service` - Postal service.
    - `ups` - UPS.
    """

    returned_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Returned at."""

    merchant_received_return_at: Annotated[Union[str, date], PropertyInfo(format="iso8601")]
    """Merchant received return at."""

    other_explanation: str
    """Other explanation. Required if and only if the return method is `other`."""

    tracking_number: str
    """Tracking number."""


class VisaChargebackConsumerMerchandiseNotAsDescribed(TypedDict, total=False):
    """Merchandise not as described.

    Required if and only if `category` is `consumer_merchandise_not_as_described`.
    """

    merchant_resolution_attempted: Required[Literal["attempted", "prohibited_by_local_law"]]
    """Merchant resolution attempted.

    - `attempted` - Attempted.
    - `prohibited_by_local_law` - Prohibited by local law.
    """

    received_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Received at."""

    return_outcome: Required[Literal["returned", "return_attempted"]]
    """Return outcome.

    - `returned` - Returned.
    - `return_attempted` - Return attempted.
    """

    return_attempted: VisaChargebackConsumerMerchandiseNotAsDescribedReturnAttempted
    """Return attempted.

    Required if and only if `return_outcome` is `return_attempted`.
    """

    returned: VisaChargebackConsumerMerchandiseNotAsDescribedReturned
    """Returned. Required if and only if `return_outcome` is `returned`."""


class VisaChargebackConsumerMerchandiseNotReceivedCardholderCancellationPriorToExpectedReceipt(TypedDict, total=False):
    """Cardholder cancellation prior to expected receipt.

    Required if and only if `cancellation_outcome` is `cardholder_cancellation_prior_to_expected_receipt`.
    """

    canceled_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Canceled at."""

    reason: str
    """Reason."""


class VisaChargebackConsumerMerchandiseNotReceivedDelayedNotReturned(TypedDict, total=False):
    """Not returned. Required if and only if `return_outcome` is `not_returned`."""

    pass


class VisaChargebackConsumerMerchandiseNotReceivedDelayedReturnAttempted(TypedDict, total=False):
    """Return attempted.

    Required if and only if `return_outcome` is `return_attempted`.
    """

    attempted_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Attempted at."""


class VisaChargebackConsumerMerchandiseNotReceivedDelayedReturned(TypedDict, total=False):
    """Returned. Required if and only if `return_outcome` is `returned`."""

    merchant_received_return_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Merchant received return at."""

    returned_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Returned at."""


class VisaChargebackConsumerMerchandiseNotReceivedDelayed(TypedDict, total=False):
    """Delayed. Required if and only if `delivery_issue` is `delayed`."""

    explanation: Required[str]
    """Explanation."""

    return_outcome: Required[Literal["not_returned", "returned", "return_attempted"]]
    """Return outcome.

    - `not_returned` - Not returned.
    - `returned` - Returned.
    - `return_attempted` - Return attempted.
    """

    not_returned: VisaChargebackConsumerMerchandiseNotReceivedDelayedNotReturned
    """Not returned. Required if and only if `return_outcome` is `not_returned`."""

    return_attempted: VisaChargebackConsumerMerchandiseNotReceivedDelayedReturnAttempted
    """Return attempted.

    Required if and only if `return_outcome` is `return_attempted`.
    """

    returned: VisaChargebackConsumerMerchandiseNotReceivedDelayedReturned
    """Returned. Required if and only if `return_outcome` is `returned`."""


class VisaChargebackConsumerMerchandiseNotReceivedDeliveredToWrongLocation(TypedDict, total=False):
    """Delivered to wrong location.

    Required if and only if `delivery_issue` is `delivered_to_wrong_location`.
    """

    agreed_location: Required[str]
    """Agreed location."""


class VisaChargebackConsumerMerchandiseNotReceivedMerchantCancellation(TypedDict, total=False):
    """Merchant cancellation.

    Required if and only if `cancellation_outcome` is `merchant_cancellation`.
    """

    canceled_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Canceled at."""


class VisaChargebackConsumerMerchandiseNotReceivedNeverDelivered(TypedDict, total=False):
    """Never delivered. Required if and only if `delivery_issue` is `never_delivered`."""

    pass


class VisaChargebackConsumerMerchandiseNotReceivedNoCancellation(TypedDict, total=False):
    """No cancellation.

    Required if and only if `cancellation_outcome` is `no_cancellation`.
    """

    pass


class VisaChargebackConsumerMerchandiseNotReceived(TypedDict, total=False):
    """Merchandise not received.

    Required if and only if `category` is `consumer_merchandise_not_received`.
    """

    cancellation_outcome: Required[
        Literal["cardholder_cancellation_prior_to_expected_receipt", "merchant_cancellation", "no_cancellation"]
    ]
    """Cancellation outcome.

    - `cardholder_cancellation_prior_to_expected_receipt` - Cardholder cancellation
      prior to expected receipt.
    - `merchant_cancellation` - Merchant cancellation.
    - `no_cancellation` - No cancellation.
    """

    delivery_issue: Required[Literal["delayed", "delivered_to_wrong_location", "never_delivered"]]
    """Delivery issue.

    - `delayed` - The merchandise was delivered, but after the last expected receipt
      date.
    - `delivered_to_wrong_location` - The merchandise was delivered to a location
      other than the one agreed with the merchant.
    - `never_delivered` - The merchandise was not delivered by the last expected
      receipt date.
    """

    last_expected_receipt_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Last expected receipt at."""

    merchant_resolution_attempted: Required[Literal["attempted", "prohibited_by_local_law"]]
    """Merchant resolution attempted.

    - `attempted` - Attempted.
    - `prohibited_by_local_law` - Prohibited by local law.
    """

    purchase_info_and_explanation: Required[str]
    """Purchase information and explanation."""

    cardholder_cancellation_prior_to_expected_receipt: (
        VisaChargebackConsumerMerchandiseNotReceivedCardholderCancellationPriorToExpectedReceipt
    )
    """Cardholder cancellation prior to expected receipt.

    Required if and only if `cancellation_outcome` is
    `cardholder_cancellation_prior_to_expected_receipt`.
    """

    delayed: VisaChargebackConsumerMerchandiseNotReceivedDelayed
    """Delayed. Required if and only if `delivery_issue` is `delayed`."""

    delivered_to_wrong_location: VisaChargebackConsumerMerchandiseNotReceivedDeliveredToWrongLocation
    """Delivered to wrong location.

    Required if and only if `delivery_issue` is `delivered_to_wrong_location`.
    """

    merchant_cancellation: VisaChargebackConsumerMerchandiseNotReceivedMerchantCancellation
    """Merchant cancellation.

    Required if and only if `cancellation_outcome` is `merchant_cancellation`.
    """

    never_delivered: VisaChargebackConsumerMerchandiseNotReceivedNeverDelivered
    """Never delivered. Required if and only if `delivery_issue` is `never_delivered`."""

    no_cancellation: VisaChargebackConsumerMerchandiseNotReceivedNoCancellation
    """No cancellation.

    Required if and only if `cancellation_outcome` is `no_cancellation`.
    """


class VisaChargebackConsumerNonReceiptOfCash(TypedDict, total=False):
    """Non-receipt of cash.

    Required if and only if `category` is `consumer_non_receipt_of_cash`.
    """

    pass


class VisaChargebackConsumerOriginalCreditTransactionNotAccepted(TypedDict, total=False):
    """Original Credit Transaction (OCT) not accepted.

    Required if and only if `category` is `consumer_original_credit_transaction_not_accepted`.
    """

    explanation: Required[str]
    """Explanation."""

    reason: Required[Literal["prohibited_by_local_laws_or_regulation", "recipient_refused"]]
    """Reason.

    - `prohibited_by_local_laws_or_regulation` - Prohibited by local laws or
      regulation.
    - `recipient_refused` - Recipient refused.
    """


class VisaChargebackConsumerQualityMerchandiseNotReturned(TypedDict, total=False):
    """Not returned. Required if and only if `return_outcome` is `not_returned`."""

    pass


class VisaChargebackConsumerQualityMerchandiseOngoingNegotiations(TypedDict, total=False):
    """Ongoing negotiations. Exclude if there is no evidence of ongoing negotiations."""

    explanation: Required[str]
    """
    Explanation of the previous ongoing negotiations between the cardholder and
    merchant.
    """

    issuer_first_notified_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Date the cardholder first notified the issuer of the dispute."""

    started_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Started at."""


class VisaChargebackConsumerQualityMerchandiseReturnAttempted(TypedDict, total=False):
    """Return attempted.

    Required if and only if `return_outcome` is `return_attempted`.
    """

    attempt_explanation: Required[str]
    """Attempt explanation."""

    attempt_reason: Required[
        Literal[
            "merchant_not_responding",
            "no_return_authorization_provided",
            "no_return_instructions",
            "requested_not_to_return",
            "return_not_accepted",
        ]
    ]
    """Attempt reason.

    - `merchant_not_responding` - Merchant not responding.
    - `no_return_authorization_provided` - No return authorization provided.
    - `no_return_instructions` - No return instructions.
    - `requested_not_to_return` - Requested not to return.
    - `return_not_accepted` - Return not accepted.
    """

    attempted_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Attempted at."""

    merchandise_disposition: Required[str]
    """Merchandise disposition."""


class VisaChargebackConsumerQualityMerchandiseReturned(TypedDict, total=False):
    """Returned. Required if and only if `return_outcome` is `returned`."""

    return_method: Required[Literal["dhl", "face_to_face", "fedex", "other", "postal_service", "ups"]]
    """Return method.

    - `dhl` - DHL.
    - `face_to_face` - Face-to-face.
    - `fedex` - FedEx.
    - `other` - Other.
    - `postal_service` - Postal service.
    - `ups` - UPS.
    """

    returned_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Returned at."""

    merchant_received_return_at: Annotated[Union[str, date], PropertyInfo(format="iso8601")]
    """Merchant received return at."""

    other_explanation: str
    """Other explanation. Required if and only if the return method is `other`."""

    tracking_number: str
    """Tracking number."""


class VisaChargebackConsumerQualityMerchandise(TypedDict, total=False):
    """Merchandise quality issue.

    Required if and only if `category` is `consumer_quality_merchandise`.
    """

    expected_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Expected at."""

    merchant_resolution_attempted: Required[Literal["attempted", "prohibited_by_local_law"]]
    """Merchant resolution attempted.

    - `attempted` - Attempted.
    - `prohibited_by_local_law` - Prohibited by local law.
    """

    purchase_info_and_quality_issue: Required[str]
    """Purchase information and quality issue."""

    received_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Received at."""

    return_outcome: Required[Literal["not_returned", "returned", "return_attempted"]]
    """Return outcome.

    - `not_returned` - Not returned.
    - `returned` - Returned.
    - `return_attempted` - Return attempted.
    """

    not_returned: VisaChargebackConsumerQualityMerchandiseNotReturned
    """Not returned. Required if and only if `return_outcome` is `not_returned`."""

    ongoing_negotiations: VisaChargebackConsumerQualityMerchandiseOngoingNegotiations
    """Ongoing negotiations. Exclude if there is no evidence of ongoing negotiations."""

    return_attempted: VisaChargebackConsumerQualityMerchandiseReturnAttempted
    """Return attempted.

    Required if and only if `return_outcome` is `return_attempted`.
    """

    returned: VisaChargebackConsumerQualityMerchandiseReturned
    """Returned. Required if and only if `return_outcome` is `returned`."""


class VisaChargebackConsumerQualityServicesCardholderCancellation(TypedDict, total=False):
    """Cardholder cancellation."""

    accepted_by_merchant: Required[Literal["accepted", "not_accepted"]]
    """Accepted by merchant.

    - `accepted` - Accepted.
    - `not_accepted` - Not accepted.
    """

    canceled_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Canceled at."""

    reason: Required[str]
    """Reason."""


class VisaChargebackConsumerQualityServicesOngoingNegotiations(TypedDict, total=False):
    """Ongoing negotiations. Exclude if there is no evidence of ongoing negotiations."""

    explanation: Required[str]
    """
    Explanation of the previous ongoing negotiations between the cardholder and
    merchant.
    """

    issuer_first_notified_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Date the cardholder first notified the issuer of the dispute."""

    started_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Started at."""


class VisaChargebackConsumerQualityServices(TypedDict, total=False):
    """Services quality issue.

    Required if and only if `category` is `consumer_quality_services`.
    """

    cardholder_cancellation: Required[VisaChargebackConsumerQualityServicesCardholderCancellation]
    """Cardholder cancellation."""

    non_fiat_currency_or_non_fungible_token_related_and_not_matching_description: Required[
        Literal["not_related", "related"]
    ]
    """Non-fiat currency or non-fungible token related and not matching description.

    - `not_related` - Not related.
    - `related` - Related.
    """

    purchase_info_and_quality_issue: Required[str]
    """Purchase information and quality issue."""

    services_received_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Services received at."""

    cardholder_paid_to_have_work_redone: Literal["did_not_pay_to_have_work_redone", "paid_to_have_work_redone"]
    """Cardholder paid to have work redone.

    - `did_not_pay_to_have_work_redone` - Cardholder did not pay to have work
      redone.
    - `paid_to_have_work_redone` - Cardholder paid to have work redone.
    """

    ongoing_negotiations: VisaChargebackConsumerQualityServicesOngoingNegotiations
    """Ongoing negotiations. Exclude if there is no evidence of ongoing negotiations."""

    restaurant_food_related: Literal["not_related", "related"]
    """
    Whether the dispute is related to the quality of food from an eating place or
    restaurant. Must be provided when Merchant Category Code (MCC) is 5812, 5813
    or 5814.

    - `not_related` - Not related.
    - `related` - Related.
    """


class VisaChargebackConsumerServicesMisrepresentationCardholderCancellation(TypedDict, total=False):
    """Cardholder cancellation."""

    accepted_by_merchant: Required[Literal["accepted", "not_accepted"]]
    """Accepted by merchant.

    - `accepted` - Accepted.
    - `not_accepted` - Not accepted.
    """

    canceled_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Canceled at."""

    reason: Required[str]
    """Reason."""


class VisaChargebackConsumerServicesMisrepresentation(TypedDict, total=False):
    """Services misrepresentation.

    Required if and only if `category` is `consumer_services_misrepresentation`.
    """

    cardholder_cancellation: Required[VisaChargebackConsumerServicesMisrepresentationCardholderCancellation]
    """Cardholder cancellation."""

    merchant_resolution_attempted: Required[Literal["attempted", "prohibited_by_local_law"]]
    """Merchant resolution attempted.

    - `attempted` - Attempted.
    - `prohibited_by_local_law` - Prohibited by local law.
    """

    misrepresentation_explanation: Required[str]
    """Misrepresentation explanation."""

    purchase_explanation: Required[str]
    """Purchase explanation."""

    received_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Received at."""


class VisaChargebackConsumerServicesNotAsDescribedCardholderCancellation(TypedDict, total=False):
    """Cardholder cancellation."""

    accepted_by_merchant: Required[Literal["accepted", "not_accepted"]]
    """Accepted by merchant.

    - `accepted` - Accepted.
    - `not_accepted` - Not accepted.
    """

    canceled_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Canceled at."""

    reason: Required[str]
    """Reason."""


class VisaChargebackConsumerServicesNotAsDescribed(TypedDict, total=False):
    """Services not as described.

    Required if and only if `category` is `consumer_services_not_as_described`.
    """

    cardholder_cancellation: Required[VisaChargebackConsumerServicesNotAsDescribedCardholderCancellation]
    """Cardholder cancellation."""

    explanation: Required[str]
    """Explanation of what was ordered and was not as described."""

    merchant_resolution_attempted: Required[Literal["attempted", "prohibited_by_local_law"]]
    """Merchant resolution attempted.

    - `attempted` - Attempted.
    - `prohibited_by_local_law` - Prohibited by local law.
    """

    received_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Received at."""


class VisaChargebackConsumerServicesNotReceivedCardholderCancellationPriorToExpectedReceipt(TypedDict, total=False):
    """Cardholder cancellation prior to expected receipt.

    Required if and only if `cancellation_outcome` is `cardholder_cancellation_prior_to_expected_receipt`.
    """

    canceled_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Canceled at."""

    reason: str
    """Reason."""


class VisaChargebackConsumerServicesNotReceivedMerchantCancellation(TypedDict, total=False):
    """Merchant cancellation.

    Required if and only if `cancellation_outcome` is `merchant_cancellation`.
    """

    canceled_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Canceled at."""


class VisaChargebackConsumerServicesNotReceivedNoCancellation(TypedDict, total=False):
    """No cancellation.

    Required if and only if `cancellation_outcome` is `no_cancellation`.
    """

    pass


class VisaChargebackConsumerServicesNotReceived(TypedDict, total=False):
    """Services not received.

    Required if and only if `category` is `consumer_services_not_received`.
    """

    cancellation_outcome: Required[
        Literal["cardholder_cancellation_prior_to_expected_receipt", "merchant_cancellation", "no_cancellation"]
    ]
    """Cancellation outcome.

    - `cardholder_cancellation_prior_to_expected_receipt` - Cardholder cancellation
      prior to expected receipt.
    - `merchant_cancellation` - Merchant cancellation.
    - `no_cancellation` - No cancellation.
    """

    last_expected_receipt_at: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """Last expected receipt at."""

    merchant_resolution_attempted: Required[Literal["attempted", "prohibited_by_local_law"]]
    """Merchant resolution attempted.

    - `attempted` - Attempted.
    - `prohibited_by_local_law` - Prohibited by local law.
    """

    purchase_info_and_explanation: Required[str]
    """Purchase information and explanation."""

    cardholder_cancellation_prior_to_expected_receipt: (
        VisaChargebackConsumerServicesNotReceivedCardholderCancellationPriorToExpectedReceipt
    )
    """Cardholder cancellation prior to expected receipt.

    Required if and only if `cancellation_outcome` is
    `cardholder_cancellation_prior_to_expected_receipt`.
    """

    merchant_cancellation: VisaChargebackConsumerServicesNotReceivedMerchantCancellation
    """Merchant cancellation.

    Required if and only if `cancellation_outcome` is `merchant_cancellation`.
    """

    no_cancellation: VisaChargebackConsumerServicesNotReceivedNoCancellation
    """No cancellation.

    Required if and only if `cancellation_outcome` is `no_cancellation`.
    """


class VisaChargebackFraud(TypedDict, total=False):
    """Fraud. Required if and only if `category` is `fraud`."""

    fraud_type: Required[
        Literal[
            "account_or_credentials_takeover",
            "card_not_received_as_issued",
            "fraudulent_application",
            "fraudulent_use_of_account_number",
            "incorrect_processing",
            "issuer_reported_counterfeit",
            "lost",
            "manipulation_of_account_holder",
            "merchant_misrepresentation",
            "miscellaneous",
            "stolen",
        ]
    ]
    """Fraud type.

    - `account_or_credentials_takeover` - Account or credentials takeover.
    - `card_not_received_as_issued` - Card not received as issued.
    - `fraudulent_application` - Fraudulent application.
    - `fraudulent_use_of_account_number` - Fraudulent use of account number.
    - `incorrect_processing` - Incorrect processing.
    - `issuer_reported_counterfeit` - Issuer reported counterfeit.
    - `lost` - Lost.
    - `manipulation_of_account_holder` - Manipulation of account holder.
    - `merchant_misrepresentation` - Merchant misrepresentation.
    - `miscellaneous` - Miscellaneous.
    - `stolen` - Stolen.
    """


class VisaChargebackProcessingErrorDuplicateTransaction(TypedDict, total=False):
    """Duplicate transaction.

    Required if and only if `error_reason` is `duplicate_transaction`.
    """

    other_transaction_id: Required[str]
    """Other transaction ID."""


class VisaChargebackProcessingErrorIncorrectAmount(TypedDict, total=False):
    """Incorrect amount. Required if and only if `error_reason` is `incorrect_amount`."""

    expected_amount: Required[int]
    """Expected amount."""


class VisaChargebackProcessingErrorPaidByOtherMeans(TypedDict, total=False):
    """Paid by other means.

    Required if and only if `error_reason` is `paid_by_other_means`.
    """

    other_form_of_payment_evidence: Required[
        Literal["canceled_check", "card_transaction", "cash_receipt", "other", "statement", "voucher"]
    ]
    """Other form of payment evidence.

    - `canceled_check` - Canceled check.
    - `card_transaction` - Card transaction.
    - `cash_receipt` - Cash receipt.
    - `other` - Other.
    - `statement` - Statement.
    - `voucher` - Voucher.
    """

    other_transaction_id: str
    """Other transaction ID."""


class VisaChargebackProcessingError(TypedDict, total=False):
    """Processing error. Required if and only if `category` is `processing_error`."""

    error_reason: Required[Literal["duplicate_transaction", "incorrect_amount", "paid_by_other_means"]]
    """Error reason.

    - `duplicate_transaction` - Duplicate transaction.
    - `incorrect_amount` - Incorrect amount.
    - `paid_by_other_means` - Paid by other means.
    """

    merchant_resolution_attempted: Required[Literal["attempted", "prohibited_by_local_law"]]
    """Merchant resolution attempted.

    - `attempted` - Attempted.
    - `prohibited_by_local_law` - Prohibited by local law.
    """

    duplicate_transaction: VisaChargebackProcessingErrorDuplicateTransaction
    """Duplicate transaction.

    Required if and only if `error_reason` is `duplicate_transaction`.
    """

    incorrect_amount: VisaChargebackProcessingErrorIncorrectAmount
    """Incorrect amount. Required if and only if `error_reason` is `incorrect_amount`."""

    paid_by_other_means: VisaChargebackProcessingErrorPaidByOtherMeans
    """Paid by other means.

    Required if and only if `error_reason` is `paid_by_other_means`.
    """


class VisaChargeback(TypedDict, total=False):
    """The chargeback details for the user submission.

    Required if and only if `category` is `chargeback`.
    """

    category: Required[
        Literal[
            "authorization",
            "consumer_canceled_merchandise",
            "consumer_canceled_recurring_transaction",
            "consumer_canceled_services",
            "consumer_counterfeit_merchandise",
            "consumer_credit_not_processed",
            "consumer_damaged_or_defective_merchandise",
            "consumer_merchandise_misrepresentation",
            "consumer_merchandise_not_as_described",
            "consumer_merchandise_not_received",
            "consumer_non_receipt_of_cash",
            "consumer_original_credit_transaction_not_accepted",
            "consumer_quality_merchandise",
            "consumer_quality_services",
            "consumer_services_misrepresentation",
            "consumer_services_not_as_described",
            "consumer_services_not_received",
            "fraud",
            "processing_error",
        ]
    ]
    """Category.

    - `authorization` - Authorization.
    - `consumer_canceled_merchandise` - Consumer: canceled merchandise.
    - `consumer_canceled_recurring_transaction` - Consumer: canceled recurring
      transaction.
    - `consumer_canceled_services` - Consumer: canceled services.
    - `consumer_counterfeit_merchandise` - Consumer: counterfeit merchandise.
    - `consumer_credit_not_processed` - Consumer: credit not processed.
    - `consumer_damaged_or_defective_merchandise` - Consumer: damaged or defective
      merchandise.
    - `consumer_merchandise_misrepresentation` - Consumer: merchandise
      misrepresentation.
    - `consumer_merchandise_not_as_described` - Consumer: merchandise not as
      described.
    - `consumer_merchandise_not_received` - Consumer: merchandise not received.
    - `consumer_non_receipt_of_cash` - Consumer: non-receipt of cash.
    - `consumer_original_credit_transaction_not_accepted` - Consumer: Original
      Credit Transaction (OCT) not accepted.
    - `consumer_quality_merchandise` - Consumer: merchandise quality issue.
    - `consumer_quality_services` - Consumer: services quality issue.
    - `consumer_services_misrepresentation` - Consumer: services misrepresentation.
    - `consumer_services_not_as_described` - Consumer: services not as described.
    - `consumer_services_not_received` - Consumer: services not received.
    - `fraud` - Fraud.
    - `processing_error` - Processing error.
    """

    authorization: VisaChargebackAuthorization
    """Authorization. Required if and only if `category` is `authorization`."""

    consumer_canceled_merchandise: VisaChargebackConsumerCanceledMerchandise
    """Canceled merchandise.

    Required if and only if `category` is `consumer_canceled_merchandise`.
    """

    consumer_canceled_recurring_transaction: VisaChargebackConsumerCanceledRecurringTransaction
    """Canceled recurring transaction.

    Required if and only if `category` is `consumer_canceled_recurring_transaction`.
    """

    consumer_canceled_services: VisaChargebackConsumerCanceledServices
    """Canceled services.

    Required if and only if `category` is `consumer_canceled_services`.
    """

    consumer_counterfeit_merchandise: VisaChargebackConsumerCounterfeitMerchandise
    """Counterfeit merchandise.

    Required if and only if `category` is `consumer_counterfeit_merchandise`.
    """

    consumer_credit_not_processed: VisaChargebackConsumerCreditNotProcessed
    """Credit not processed.

    Required if and only if `category` is `consumer_credit_not_processed`.
    """

    consumer_damaged_or_defective_merchandise: VisaChargebackConsumerDamagedOrDefectiveMerchandise
    """Damaged or defective merchandise.

    Required if and only if `category` is
    `consumer_damaged_or_defective_merchandise`.
    """

    consumer_merchandise_misrepresentation: VisaChargebackConsumerMerchandiseMisrepresentation
    """Merchandise misrepresentation.

    Required if and only if `category` is `consumer_merchandise_misrepresentation`.
    """

    consumer_merchandise_not_as_described: VisaChargebackConsumerMerchandiseNotAsDescribed
    """Merchandise not as described.

    Required if and only if `category` is `consumer_merchandise_not_as_described`.
    """

    consumer_merchandise_not_received: VisaChargebackConsumerMerchandiseNotReceived
    """Merchandise not received.

    Required if and only if `category` is `consumer_merchandise_not_received`.
    """

    consumer_non_receipt_of_cash: VisaChargebackConsumerNonReceiptOfCash
    """Non-receipt of cash.

    Required if and only if `category` is `consumer_non_receipt_of_cash`.
    """

    consumer_original_credit_transaction_not_accepted: VisaChargebackConsumerOriginalCreditTransactionNotAccepted
    """Original Credit Transaction (OCT) not accepted.

    Required if and only if `category` is
    `consumer_original_credit_transaction_not_accepted`.
    """

    consumer_quality_merchandise: VisaChargebackConsumerQualityMerchandise
    """Merchandise quality issue.

    Required if and only if `category` is `consumer_quality_merchandise`.
    """

    consumer_quality_services: VisaChargebackConsumerQualityServices
    """Services quality issue.

    Required if and only if `category` is `consumer_quality_services`.
    """

    consumer_services_misrepresentation: VisaChargebackConsumerServicesMisrepresentation
    """Services misrepresentation.

    Required if and only if `category` is `consumer_services_misrepresentation`.
    """

    consumer_services_not_as_described: VisaChargebackConsumerServicesNotAsDescribed
    """Services not as described.

    Required if and only if `category` is `consumer_services_not_as_described`.
    """

    consumer_services_not_received: VisaChargebackConsumerServicesNotReceived
    """Services not received.

    Required if and only if `category` is `consumer_services_not_received`.
    """

    fraud: VisaChargebackFraud
    """Fraud. Required if and only if `category` is `fraud`."""

    processing_error: VisaChargebackProcessingError
    """Processing error. Required if and only if `category` is `processing_error`."""


class VisaMerchantPrearbitrationDecline(TypedDict, total=False):
    """The merchant pre-arbitration decline details for the user submission.

    Required if and only if `category` is `merchant_prearbitration_decline`.
    """

    reason: Required[str]
    """The reason for declining the merchant's pre-arbitration request."""


class VisaUserPrearbitrationCategoryChange(TypedDict, total=False):
    """Category change details for the pre-arbitration request.

    Should only be populated if the category of the dispute is being changed as part of the pre-arbitration request.
    """

    category: Required[
        Literal[
            "authorization",
            "consumer_canceled_merchandise",
            "consumer_canceled_recurring_transaction",
            "consumer_canceled_services",
            "consumer_counterfeit_merchandise",
            "consumer_credit_not_processed",
            "consumer_damaged_or_defective_merchandise",
            "consumer_merchandise_misrepresentation",
            "consumer_merchandise_not_as_described",
            "consumer_merchandise_not_received",
            "consumer_non_receipt_of_cash",
            "consumer_original_credit_transaction_not_accepted",
            "consumer_quality_merchandise",
            "consumer_quality_services",
            "consumer_services_misrepresentation",
            "consumer_services_not_as_described",
            "consumer_services_not_received",
            "fraud",
            "processing_error",
        ]
    ]
    """The category the dispute is being changed to.

    - `authorization` - Authorization.
    - `consumer_canceled_merchandise` - Consumer: canceled merchandise.
    - `consumer_canceled_recurring_transaction` - Consumer: canceled recurring
      transaction.
    - `consumer_canceled_services` - Consumer: canceled services.
    - `consumer_counterfeit_merchandise` - Consumer: counterfeit merchandise.
    - `consumer_credit_not_processed` - Consumer: credit not processed.
    - `consumer_damaged_or_defective_merchandise` - Consumer: damaged or defective
      merchandise.
    - `consumer_merchandise_misrepresentation` - Consumer: merchandise
      misrepresentation.
    - `consumer_merchandise_not_as_described` - Consumer: merchandise not as
      described.
    - `consumer_merchandise_not_received` - Consumer: merchandise not received.
    - `consumer_non_receipt_of_cash` - Consumer: non-receipt of cash.
    - `consumer_original_credit_transaction_not_accepted` - Consumer: Original
      Credit Transaction (OCT) not accepted.
    - `consumer_quality_merchandise` - Consumer: merchandise quality issue.
    - `consumer_quality_services` - Consumer: services quality issue.
    - `consumer_services_misrepresentation` - Consumer: services misrepresentation.
    - `consumer_services_not_as_described` - Consumer: services not as described.
    - `consumer_services_not_received` - Consumer: services not received.
    - `fraud` - Fraud.
    - `processing_error` - Processing error.
    """

    reason: Required[str]
    """The reason for the category change."""


class VisaUserPrearbitration(TypedDict, total=False):
    """The user pre-arbitration details for the user submission.

    Required if and only if `category` is `user_prearbitration`.
    """

    reason: Required[str]
    """The reason for the pre-arbitration request."""

    category_change: VisaUserPrearbitrationCategoryChange
    """Category change details for the pre-arbitration request.

    Should only be populated if the category of the dispute is being changed as part
    of the pre-arbitration request.
    """


class Visa(TypedDict, total=False):
    """The Visa-specific parameters for the dispute.

    Required if and only if `network` is `visa`.
    """

    category: Required[Literal["chargeback", "merchant_prearbitration_decline", "user_prearbitration"]]
    """The category of the user submission.

    Details specific to the category are required under the sub-object with the same
    identifier as the category.

    - `chargeback` - Chargeback.
    - `merchant_prearbitration_decline` - Merchant pre-arbitration decline.
    - `user_prearbitration` - User pre-arbitration.
    """

    chargeback: VisaChargeback
    """The chargeback details for the user submission.

    Required if and only if `category` is `chargeback`.
    """

    merchant_prearbitration_decline: VisaMerchantPrearbitrationDecline
    """The merchant pre-arbitration decline details for the user submission.

    Required if and only if `category` is `merchant_prearbitration_decline`.
    """

    user_prearbitration: VisaUserPrearbitration
    """The user pre-arbitration details for the user submission.

    Required if and only if `category` is `user_prearbitration`.
    """
