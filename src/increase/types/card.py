# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "Card",
    "AuthorizationControls",
    "AuthorizationControlsMerchantAcceptorIdentifier",
    "AuthorizationControlsMerchantAcceptorIdentifierAllowed",
    "AuthorizationControlsMerchantAcceptorIdentifierBlocked",
    "AuthorizationControlsMerchantCategoryCode",
    "AuthorizationControlsMerchantCategoryCodeAllowed",
    "AuthorizationControlsMerchantCategoryCodeBlocked",
    "AuthorizationControlsMerchantCountry",
    "AuthorizationControlsMerchantCountryAllowed",
    "AuthorizationControlsMerchantCountryBlocked",
    "AuthorizationControlsUsage",
    "AuthorizationControlsUsageMultiUse",
    "AuthorizationControlsUsageMultiUseSpendingLimit",
    "AuthorizationControlsUsageMultiUseSpendingLimitMerchantCategoryCode",
    "AuthorizationControlsUsageSingleUse",
    "AuthorizationControlsUsageSingleUseSettlementAmount",
    "BillingAddress",
    "CardProgram",
    "CardProgramCommercialChoiceOmni",
    "CardProgramFleet",
    "CardProgramFleetPrompt",
    "CardProgramFleetPurchaseRestrictions",
    "CardProgramFleetPurchaseRestrictionsAllowedCategory",
    "CardProgramFleetPurchaseRestrictionsAllowedGasolineGrade",
    "CardholderName",
    "DigitalWallet",
    "Renewal",
    "ReplacementFor",
]


class AuthorizationControlsMerchantAcceptorIdentifierAllowed(BaseModel):
    identifier: str
    """The Merchant Acceptor ID."""


class AuthorizationControlsMerchantAcceptorIdentifierBlocked(BaseModel):
    identifier: str
    """The Merchant Acceptor ID."""


class AuthorizationControlsMerchantAcceptorIdentifier(BaseModel):
    """
    Restricts which Merchant Acceptor IDs are allowed or blocked for authorizations on this card.
    """

    allowed: Optional[List[AuthorizationControlsMerchantAcceptorIdentifierAllowed]] = None
    """The Merchant Acceptor IDs that are allowed for authorizations on this card."""

    blocked: Optional[List[AuthorizationControlsMerchantAcceptorIdentifierBlocked]] = None
    """The Merchant Acceptor IDs that are blocked for authorizations on this card."""


class AuthorizationControlsMerchantCategoryCodeAllowed(BaseModel):
    code: str
    """The Merchant Category Code (MCC)."""


class AuthorizationControlsMerchantCategoryCodeBlocked(BaseModel):
    code: str
    """The Merchant Category Code (MCC)."""


class AuthorizationControlsMerchantCategoryCode(BaseModel):
    """
    Restricts which Merchant Category Codes are allowed or blocked for authorizations on this card.
    """

    allowed: Optional[List[AuthorizationControlsMerchantCategoryCodeAllowed]] = None
    """The Merchant Category Codes that are allowed for authorizations on this card."""

    blocked: Optional[List[AuthorizationControlsMerchantCategoryCodeBlocked]] = None
    """The Merchant Category Codes that are blocked for authorizations on this card."""


class AuthorizationControlsMerchantCountryAllowed(BaseModel):
    country: str
    """The ISO 3166-1 alpha-2 country code."""


class AuthorizationControlsMerchantCountryBlocked(BaseModel):
    country: str
    """The ISO 3166-1 alpha-2 country code."""


class AuthorizationControlsMerchantCountry(BaseModel):
    """
    Restricts which merchant countries are allowed or blocked for authorizations on this card.
    """

    allowed: Optional[List[AuthorizationControlsMerchantCountryAllowed]] = None
    """The merchant countries that are allowed for authorizations on this card."""

    blocked: Optional[List[AuthorizationControlsMerchantCountryBlocked]] = None
    """The merchant countries that are blocked for authorizations on this card."""


class AuthorizationControlsUsageMultiUseSpendingLimitMerchantCategoryCode(BaseModel):
    code: str
    """The Merchant Category Code (MCC)."""


class AuthorizationControlsUsageMultiUseSpendingLimit(BaseModel):
    interval: Literal["all_time", "per_transaction", "per_day", "per_week", "per_month"]
    """The interval at which the spending limit is enforced.

    - `all_time` - The spending limit applies over the lifetime of the card.
    - `per_transaction` - The spending limit applies per transaction.
    - `per_day` - The spending limit applies per day. Resets nightly at midnight
      UTC.
    - `per_week` - The spending limit applies per week. Resets weekly on Mondays at
      midnight UTC.
    - `per_month` - The spending limit applies per month. Resets on the first of the
      month, midnight UTC.
    """

    merchant_category_codes: Optional[List[AuthorizationControlsUsageMultiUseSpendingLimitMerchantCategoryCode]] = None
    """The Merchant Category Codes (MCCs) this spending limit applies to.

    If not set, the limit applies to all transactions.
    """

    settlement_amount: int
    """The maximum settlement amount permitted in the given interval."""


class AuthorizationControlsUsageMultiUse(BaseModel):
    """Controls for multi-use cards.

    Required if and only if `category` is `multi_use`.
    """

    spending_limits: Optional[List[AuthorizationControlsUsageMultiUseSpendingLimit]] = None
    """Spending limits for this card.

    The most restrictive limit applies if multiple limits match.
    """


class AuthorizationControlsUsageSingleUseSettlementAmount(BaseModel):
    """The settlement amount constraint for this single-use card."""

    comparison: Literal["equals", "less_than_or_equals"]
    """The operator used to compare the settlement amount.

    - `equals` - The settlement amount must be exactly the specified value.
    - `less_than_or_equals` - The settlement amount must be less than or equal to
      the specified value.
    """

    value: int
    """The settlement amount value."""


class AuthorizationControlsUsageSingleUse(BaseModel):
    """Controls for single-use cards.

    Required if and only if `category` is `single_use`.
    """

    settlement_amount: AuthorizationControlsUsageSingleUseSettlementAmount
    """The settlement amount constraint for this single-use card."""


class AuthorizationControlsUsage(BaseModel):
    """Controls how many times this card can be used."""

    category: Literal["single_use", "multi_use"]
    """Whether the card is for a single use or multiple uses.

    - `single_use` - The card can only be used for a single authorization.
    - `multi_use` - The card can be used for multiple authorizations.
    """

    multi_use: Optional[AuthorizationControlsUsageMultiUse] = None
    """Controls for multi-use cards.

    Required if and only if `category` is `multi_use`.
    """

    single_use: Optional[AuthorizationControlsUsageSingleUse] = None
    """Controls for single-use cards.

    Required if and only if `category` is `single_use`.
    """


class AuthorizationControls(BaseModel):
    """Controls that restrict how this card can be used."""

    merchant_acceptor_identifier: Optional[AuthorizationControlsMerchantAcceptorIdentifier] = None
    """
    Restricts which Merchant Acceptor IDs are allowed or blocked for authorizations
    on this card.
    """

    merchant_category_code: Optional[AuthorizationControlsMerchantCategoryCode] = None
    """
    Restricts which Merchant Category Codes are allowed or blocked for
    authorizations on this card.
    """

    merchant_country: Optional[AuthorizationControlsMerchantCountry] = None
    """
    Restricts which merchant countries are allowed or blocked for authorizations on
    this card.
    """

    usage: Optional[AuthorizationControlsUsage] = None
    """Controls how many times this card can be used."""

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


class BillingAddress(BaseModel):
    """The Card's billing address."""

    city: Optional[str] = None
    """The city of the billing address."""

    line1: Optional[str] = None
    """The first line of the billing address."""

    line2: Optional[str] = None
    """The second line of the billing address."""

    postal_code: Optional[str] = None
    """The postal code of the billing address."""

    state: Optional[str] = None
    """The US state of the billing address."""


class CardProgramCommercialChoiceOmni(BaseModel):
    """Details for a Commercial Choice Omni card.

    Present if and only if `program_type` is equal to `commercial_choice_omni`.
    """

    rate: Optional[str] = None
    """The interchange rate for the card as a string containing a decimal number.

    For example, 2.5% would be represented as "0.025".
    """


class CardProgramFleetPrompt(BaseModel):
    category: Literal[
        "generic_identifier",
        "vehicle_identifier",
        "driver_identifier",
        "odometer_reading",
        "trailer_number",
        "employee_number",
        "work_order_or_purchase_order_number",
    ]
    """The data to prompt for.

    - `generic_identifier` - A generic identifier. The terminal prompts for "User
      ID".
    - `vehicle_identifier` - The identifier of the vehicle.
    - `driver_identifier` - The identifier of the driver.
    - `odometer_reading` - The odometer reading of the vehicle.
    - `trailer_number` - The trailer number.
    - `employee_number` - The employee number.
    - `work_order_or_purchase_order_number` - The work order or purchase order
      number. Do not use this for cards that are also stored on file with merchants.
    """


class CardProgramFleetPurchaseRestrictionsAllowedCategory(BaseModel):
    category: Literal[
        "gasoline",
        "diesel",
        "off_road_fuel",
        "electric_vehicle_charging",
        "natural_gas",
        "kerosene",
        "aviation_fuel",
        "marine_fuel",
        "packaged_fuel",
        "vehicle_products_and_services",
        "aviation_products_and_services",
        "marine_products_and_services",
        "merchandise",
        "store_services",
        "tobacco",
        "alcohol",
        "food",
        "lottery",
        "money_orders",
        "health_and_beauty",
        "general_publications",
        "prepaid_and_bill_pay",
        "cannabinoids",
    ]
    """The category that is allowed.

    - `gasoline` - Dispensed gasoline, including ethanol blends.
    - `diesel` - Dispensed diesel, including biodiesel, diesel exhaust fluid, and
      heating oil.
    - `off_road_fuel` - Dispensed off-road fuels, such as non-taxable gasoline and
      diesel and reefer fuel.
    - `electric_vehicle_charging` - Electric vehicle charging.
    - `natural_gas` - Dispensed compressed or liquefied natural gas, including
      hydrogen blends.
    - `kerosene` - Dispensed kerosene.
    - `aviation_fuel` - Aviation fuels.
    - `marine_fuel` - Marine fuels.
    - `packaged_fuel` - Packaged fuels sold in bulk, including containers of diesel
      exhaust fluid.
    - `vehicle_products_and_services` - Vehicle products and services, such as motor
      oil, car washes, and repairs.
    - `aviation_products_and_services` - Aviation products and services.
    - `marine_products_and_services` - Marine products and services.
    - `merchandise` - General merchandise.
    - `store_services` - Store services.
    - `tobacco` - Tobacco products.
    - `alcohol` - Alcohol.
    - `food` - Food and non-alcoholic beverages.
    - `lottery` - Lottery tickets.
    - `money_orders` - Money orders.
    - `health_and_beauty` - Health and beauty care products.
    - `general_publications` - General publications, such as newspapers and
      magazines.
    - `prepaid_and_bill_pay` - Prepaid cards and bill payments.
    - `cannabinoids` - Cannabinoid products.
    """


class CardProgramFleetPurchaseRestrictionsAllowedGasolineGrade(BaseModel):
    grade: Literal["regular", "mid_or_plus", "premium_or_super"]
    """The grade of gasoline that is allowed.

    - `regular` - Regular gasoline, including blends.
    - `mid_or_plus` - Mid-grade or plus gasoline, including blends.
    - `premium_or_super` - Premium or super gasoline, including blends.
    """


class CardProgramFleetPurchaseRestrictions(BaseModel):
    """Restricts what the card can be used to purchase at fuel merchants.

    If not present, the card is not restricted.
    """

    allowed_categories: List[CardProgramFleetPurchaseRestrictionsAllowedCategory]
    """The categories of products and services the card can be used to purchase.

    Purchases in every other category are restricted.
    """

    allowed_gasoline_grades: Optional[List[CardProgramFleetPurchaseRestrictionsAllowedGasolineGrade]] = None
    """The grades of gasoline the card can be used to purchase.

    If not present, every grade is allowed.
    """


class CardProgramFleet(BaseModel):
    """Details for a fleet card.

    Present if and only if `program_type` is equal to `fleet`.
    """

    prompts: Optional[List[CardProgramFleetPrompt]] = None
    """The data the terminal prompts the cardholder for when the card is used, in
    order.

    If not present, the cardholder is not prompted.
    """

    purchase_restrictions: Optional[CardProgramFleetPurchaseRestrictions] = None
    """Restricts what the card can be used to purchase at fuel merchants.

    If not present, the card is not restricted.
    """


class CardProgram(BaseModel):
    """Details about the specific type of card program the Card was created with."""

    commercial_choice_omni: Optional[CardProgramCommercialChoiceOmni] = None
    """Details for a Commercial Choice Omni card.

    Present if and only if `program_type` is equal to `commercial_choice_omni`.
    """

    fleet: Optional[CardProgramFleet] = None
    """Details for a fleet card.

    Present if and only if `program_type` is equal to `fleet`.
    """

    program_type: Literal[
        "corporate_credit",
        "corporate_prepaid",
        "business_credit",
        "business_debit",
        "consumer_credit",
        "consumer_debit",
        "workplace_benefits_prepaid",
        "fleet",
        "commercial_choice_omni",
        "employee_benefits_prepaid",
    ]
    """The type of card.

    - `corporate_credit` - A corporate credit card.
    - `corporate_prepaid` - A corporate prepaid card.
    - `business_credit` - A business credit card.
    - `business_debit` - A business debit card.
    - `consumer_credit` - A consumer credit card.
    - `consumer_debit` - A consumer debit card.
    - `workplace_benefits_prepaid` - A prepaid card for workplace benefits
      (FSA/HRA).
    - `fleet` - A fleet card for managing fuel and vehicle expenses.
    - `commercial_choice_omni` - A virtual-only commercial card product for custom
      interchange agreements.
    - `employee_benefits_prepaid` - A prepaid card for employee benefits, such as a
      health savings account (HSA).
    """


class CardholderName(BaseModel):
    """The name of the cardholder.

    Used to respond to Account Name Inquiry requests from acquirers in Card Validations.
    """

    first: str
    """The cardholder's first name."""

    last: str
    """The cardholder's last name."""

    middle: Optional[str] = None
    """The cardholder's middle name."""


class DigitalWallet(BaseModel):
    """
    The contact information used in the two-factor steps for digital wallet card creation. At least one field must be present to complete the digital wallet steps.
    """

    digital_card_profile_id: Optional[str] = None
    """The digital card profile assigned to this digital card.

    Card profiles may also be assigned at the program level.
    """

    email: Optional[str] = None
    """
    An email address that can be used to verify the cardholder via one-time passcode
    over email.
    """

    phone: Optional[str] = None
    """
    A phone number that can be used to verify the cardholder via one-time passcode
    over SMS. Returned in [E.164](https://en.wikipedia.org/wiki/E.164) format, for
    example `+14155550123`.
    """


class Renewal(BaseModel):
    previous_expiration_month: int
    """
    The month the Card expired in before this renewal, in M format (e.g., August is
    8).
    """

    previous_expiration_year: int
    """The year the Card expired in before this renewal, in YYYY format (e.g., 2025)."""

    renewed_at: datetime
    """
    The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time at which
    the Card was renewed.
    """


class ReplacementFor(BaseModel):
    """Details about the Card this Card replaces, if it was created as a replacement."""

    card_id: str
    """The identifier of the replaced Card."""

    reason: Literal["expiring", "lost", "stolen", "fraud"]
    """Why the Card was replaced.

    Only `expiring` notifies merchants that have the replaced Card on file of the
    new Card and moves Digital Wallet Tokens on the replaced Card that have not been
    deactivated to the new Card.

    - `expiring` - The replaced card is expiring. Merchants with the replaced card
      on file will be notified of the new card, and its digital wallet tokens that
      have not been deactivated will move to the new card.
    - `lost` - The replaced card was lost. Merchants will not be notified of the new
      card.
    - `stolen` - The replaced card was stolen. Merchants will not be notified of the
      new card.
    - `fraud` - The replaced card was used fraudulently. Merchants will not be
      notified of the new card.
    """


class Card(BaseModel):
    """Cards may operate on credit, debit, or prepaid BINs.

    They’ll immediately work for online purchases after you create them. All cards work on a good funds model, and maintain a maximum limit of 100% of the Account’s available balance at the time of transaction. Funds are deducted from the Account upon transaction settlement. For more information, see our guide on [managing cards](https://increase.com/documentation/managing-cards).
    """

    id: str
    """The card identifier."""

    account_id: str
    """The identifier for the account this card belongs to."""

    authorization_controls: Optional[AuthorizationControls] = None
    """Controls that restrict how this card can be used."""

    billing_address: BillingAddress
    """The Card's billing address."""

    bin: str
    """The Bank Identification Number (BIN) of the Card."""

    card_program: CardProgram
    """Details about the specific type of card program the Card was created with."""

    cardholder_name: Optional[CardholderName] = None
    """The name of the cardholder.

    Used to respond to Account Name Inquiry requests from acquirers in Card
    Validations.
    """

    created_at: datetime
    """
    The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time at which
    the Card was created.
    """

    description: Optional[str] = None
    """The card's description for display purposes."""

    digital_wallet: Optional[DigitalWallet] = None
    """
    The contact information used in the two-factor steps for digital wallet card
    creation. At least one field must be present to complete the digital wallet
    steps.
    """

    entity_id: Optional[str] = None
    """The identifier for the entity associated with this card."""

    expiration_month: int
    """The month the card expires in M format (e.g., August is 8)."""

    expiration_year: int
    """The year the card expires in YYYY format (e.g., 2025)."""

    idempotency_key: Optional[str] = None
    """The idempotency key you chose for this object.

    This value is unique across Increase and is used to ensure that a request is
    only processed once. Learn more about
    [idempotency](https://increase.com/documentation/idempotency-keys).
    """

    last4: str
    """The last 4 digits of the Card's Primary Account Number."""

    renewals: List[Renewal]
    """Completed renewals of this Card, sorted by `renewed_at` in ascending order.

    Each renewal records the expiration date the Card had before it was renewed.
    """

    replacement_for: Optional[ReplacementFor] = None
    """Details about the Card this Card replaces, if it was created as a replacement."""

    status: Literal["active", "disabled", "canceled"]
    """This indicates if payments can be made with the card.

    - `active` - The card is active.
    - `disabled` - The card is temporarily disabled.
    - `canceled` - The card is permanently canceled.
    """

    type: Literal["card"]
    """A constant representing the object's type.

    For this resource it will always be `card`.
    """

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
