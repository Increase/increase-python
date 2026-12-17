# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal, Required, TypedDict

__all__ = [
    "CardCreateParams",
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
    "ReplacementFor",
]


class CardCreateParams(TypedDict, total=False):
    account_id: Required[str]
    """The Account the card should belong to."""

    authorization_controls: AuthorizationControls
    """Controls that restrict how this card can be used."""

    billing_address: BillingAddress
    """The card's billing address.

    This is used in card authorizations to
    [validate the address provided by the acquirer](/documentation/address-verification-system-codes-and-overrides).
    If not provided, the address associated with the account's entity will be used.
    """

    card_program: CardProgram
    """Details about the specific type of card program being created."""

    cardholder_name: CardholderName
    """The name of the cardholder.

    Used to respond to Account Name Inquiry requests from acquirers in Card
    Validations.
    """

    description: str
    """The description you choose to give the card."""

    digital_wallet: DigitalWallet
    """
    The contact information used in the two-factor steps for digital wallet card
    creation. To add the card to a digital wallet, you may supply an email or phone
    number with this request. Otherwise, subscribe and then action a Real Time
    Decision with the category `digital_wallet_token_requested` or
    `digital_wallet_authentication_requested`.
    """

    entity_id: str
    """The Entity the card belongs to.

    You only need to supply this in rare situations when the card is not for the
    Account holder.
    """

    replacement_for: ReplacementFor
    """Details about the Card this Card replaces.

    Supply this when issuing a new Card to take over from an existing one. The
    replaced Card is not canceled.
    """


class AuthorizationControlsMerchantAcceptorIdentifierAllowed(TypedDict, total=False):
    identifier: Required[str]
    """The Merchant Acceptor ID."""


class AuthorizationControlsMerchantAcceptorIdentifierBlocked(TypedDict, total=False):
    identifier: Required[str]
    """The Merchant Acceptor ID."""


class AuthorizationControlsMerchantAcceptorIdentifier(TypedDict, total=False):
    """
    Restricts which Merchant Acceptor IDs are allowed or blocked for authorizations on this card.
    """

    allowed: Iterable[AuthorizationControlsMerchantAcceptorIdentifierAllowed]
    """The Merchant Acceptor IDs that are allowed for authorizations on this card.

    Authorizations with Merchant Acceptor IDs not in this list will be declined.
    """

    blocked: Iterable[AuthorizationControlsMerchantAcceptorIdentifierBlocked]
    """The Merchant Acceptor IDs that are blocked for authorizations on this card.

    Authorizations with Merchant Acceptor IDs in this list will be declined.
    """


class AuthorizationControlsMerchantCategoryCodeAllowed(TypedDict, total=False):
    code: Required[str]
    """The Merchant Category Code."""


class AuthorizationControlsMerchantCategoryCodeBlocked(TypedDict, total=False):
    code: Required[str]
    """The Merchant Category Code."""


class AuthorizationControlsMerchantCategoryCode(TypedDict, total=False):
    """
    Restricts which Merchant Category Codes are allowed or blocked for authorizations on this card.
    """

    allowed: Iterable[AuthorizationControlsMerchantCategoryCodeAllowed]
    """The Merchant Category Codes that are allowed for authorizations on this card.

    Authorizations with Merchant Category Codes not in this list will be declined.
    """

    blocked: Iterable[AuthorizationControlsMerchantCategoryCodeBlocked]
    """The Merchant Category Codes that are blocked for authorizations on this card.

    Authorizations with Merchant Category Codes in this list will be declined.
    """


class AuthorizationControlsMerchantCountryAllowed(TypedDict, total=False):
    country: Required[str]
    """The ISO 3166-1 alpha-2 country code."""


class AuthorizationControlsMerchantCountryBlocked(TypedDict, total=False):
    country: Required[str]
    """The ISO 3166-1 alpha-2 country code."""


class AuthorizationControlsMerchantCountry(TypedDict, total=False):
    """
    Restricts which merchant countries are allowed or blocked for authorizations on this card.
    """

    allowed: Iterable[AuthorizationControlsMerchantCountryAllowed]
    """The merchant countries that are allowed for authorizations on this card.

    Authorizations with merchant countries not in this list will be declined.
    """

    blocked: Iterable[AuthorizationControlsMerchantCountryBlocked]
    """The merchant countries that are blocked for authorizations on this card.

    Authorizations with merchant countries in this list will be declined.
    """


class AuthorizationControlsUsageMultiUseSpendingLimitMerchantCategoryCode(TypedDict, total=False):
    code: Required[str]
    """The Merchant Category Code."""


class AuthorizationControlsUsageMultiUseSpendingLimit(TypedDict, total=False):
    interval: Required[Literal["all_time", "per_transaction", "per_day", "per_week", "per_month"]]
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

    settlement_amount: Required[int]
    """The maximum settlement amount permitted in the given interval."""

    merchant_category_codes: Iterable[AuthorizationControlsUsageMultiUseSpendingLimitMerchantCategoryCode]
    """The Merchant Category Codes this spending limit applies to.

    If not set, the limit applies to all transactions.
    """


class AuthorizationControlsUsageMultiUse(TypedDict, total=False):
    """Controls for multi-use cards.

    Required if and only if `category` is `multi_use`.
    """

    spending_limits: Iterable[AuthorizationControlsUsageMultiUseSpendingLimit]
    """Spending limits for this card.

    The most restrictive limit applies if multiple limits match.
    """


class AuthorizationControlsUsageSingleUseSettlementAmount(TypedDict, total=False):
    """The settlement amount constraint for this single-use card."""

    comparison: Required[Literal["equals", "less_than_or_equals"]]
    """The operator used to compare the settlement amount.

    - `equals` - The settlement amount must be exactly the specified value.
    - `less_than_or_equals` - The settlement amount must be less than or equal to
      the specified value.
    """

    value: Required[int]
    """The settlement amount value."""


class AuthorizationControlsUsageSingleUse(TypedDict, total=False):
    """Controls for single-use cards.

    Required if and only if `category` is `single_use`.
    """

    settlement_amount: Required[AuthorizationControlsUsageSingleUseSettlementAmount]
    """The settlement amount constraint for this single-use card."""


class AuthorizationControlsUsage(TypedDict, total=False):
    """Controls how many times this card can be used."""

    category: Required[Literal["single_use", "multi_use"]]
    """Whether the card is for a single use or multiple uses.

    - `single_use` - The card can only be used for a single authorization.
    - `multi_use` - The card can be used for multiple authorizations.
    """

    multi_use: AuthorizationControlsUsageMultiUse
    """Controls for multi-use cards.

    Required if and only if `category` is `multi_use`.
    """

    single_use: AuthorizationControlsUsageSingleUse
    """Controls for single-use cards.

    Required if and only if `category` is `single_use`.
    """


class AuthorizationControls(TypedDict, total=False, extra_items=object):  # type: ignore[call-arg]
    """Controls that restrict how this card can be used."""

    merchant_acceptor_identifier: AuthorizationControlsMerchantAcceptorIdentifier
    """
    Restricts which Merchant Acceptor IDs are allowed or blocked for authorizations
    on this card.
    """

    merchant_category_code: AuthorizationControlsMerchantCategoryCode
    """
    Restricts which Merchant Category Codes are allowed or blocked for
    authorizations on this card.
    """

    merchant_country: AuthorizationControlsMerchantCountry
    """
    Restricts which merchant countries are allowed or blocked for authorizations on
    this card.
    """

    usage: AuthorizationControlsUsage
    """Controls how many times this card can be used."""


class BillingAddress(TypedDict, total=False):
    """The card's billing address.

    This is used in card authorizations to [validate the address provided by the acquirer](/documentation/address-verification-system-codes-and-overrides). If not provided, the address associated with the account's entity will be used.
    """

    city: Required[str]
    """The city of the billing address."""

    line1: Required[str]
    """The first line of the billing address."""

    postal_code: Required[str]
    """The postal code of the billing address."""

    state: Required[str]
    """The US state of the billing address."""

    line2: str
    """The second line of the billing address."""


class CardProgramCommercialChoiceOmni(TypedDict, total=False):
    """Details for a Commercial Choice Omni card.

    Required if `program_type` is equal to `commercial_choice_omni`.
    """

    rate: str
    """The interchange rate for the card as a string containing a decimal number.

    For example, 2.5% would be represented as "0.025". The rate must be one of the
    rates set up for your program, and is required if your program has more than
    one.
    """


class CardProgramFleetPrompt(TypedDict, total=False):
    category: Required[
        Literal[
            "generic_identifier",
            "vehicle_identifier",
            "driver_identifier",
            "odometer_reading",
            "trailer_number",
            "employee_number",
            "work_order_or_purchase_order_number",
        ]
    ]
    """The data to prompt for.

    Each category can only be prompted for once, and only one of
    `generic_identifier`, `vehicle_identifier`, and `driver_identifier` can be
    prompted for.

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


class CardProgramFleetPurchaseRestrictionsAllowedCategory(TypedDict, total=False):
    category: Required[
        Literal[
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


class CardProgramFleetPurchaseRestrictionsAllowedGasolineGrade(TypedDict, total=False):
    grade: Required[Literal["regular", "mid_or_plus", "premium_or_super"]]
    """The grade of gasoline that is allowed.

    - `regular` - Regular gasoline, including blends.
    - `mid_or_plus` - Mid-grade or plus gasoline, including blends.
    - `premium_or_super` - Premium or super gasoline, including blends.
    """


class CardProgramFleetPurchaseRestrictions(TypedDict, total=False):
    """Restricts what the card can be used to purchase at fuel merchants.

    The restrictions are enforced by terminals that support Visa Fleet chip cards. If not provided, the card is not restricted.
    """

    allowed_categories: Required[Iterable[CardProgramFleetPurchaseRestrictionsAllowedCategory]]
    """The categories of products and services the card can be used to purchase.

    Purchases in every other category are restricted.
    """

    allowed_gasoline_grades: Iterable[CardProgramFleetPurchaseRestrictionsAllowedGasolineGrade]
    """The grades of gasoline the card can be used to purchase.

    Requires `gasoline` to be an allowed category. If not provided, every grade is
    allowed.
    """


class CardProgramFleet(TypedDict, total=False):
    """Details for a fleet card. Required if `program_type` is equal to `fleet`."""

    prompts: Iterable[CardProgramFleetPrompt]
    """The data the terminal prompts the cardholder for when the card is used, in
    order.

    The cardholder enters each value as digits and can skip a prompt. If not
    provided, the cardholder is not prompted.
    """

    purchase_restrictions: CardProgramFleetPurchaseRestrictions
    """Restricts what the card can be used to purchase at fuel merchants.

    The restrictions are enforced by terminals that support Visa Fleet chip cards.
    If not provided, the card is not restricted.
    """


class CardProgram(TypedDict, total=False):
    """Details about the specific type of card program being created."""

    program_type: Required[
        Literal[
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
    ]
    """The type of card to create.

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

    commercial_choice_omni: CardProgramCommercialChoiceOmni
    """Details for a Commercial Choice Omni card.

    Required if `program_type` is equal to `commercial_choice_omni`.
    """

    fleet: CardProgramFleet
    """Details for a fleet card. Required if `program_type` is equal to `fleet`."""


class CardholderName(TypedDict, total=False):
    """The name of the cardholder.

    Used to respond to Account Name Inquiry requests from acquirers in Card Validations.
    """

    first: Required[str]
    """The cardholder's first name."""

    last: Required[str]
    """The cardholder's last name."""

    middle: str
    """The cardholder's middle name."""


class DigitalWallet(TypedDict, total=False):
    """
    The contact information used in the two-factor steps for digital wallet card creation. To add the card to a digital wallet, you may supply an email or phone number with this request. Otherwise, subscribe and then action a Real Time Decision with the category `digital_wallet_token_requested` or `digital_wallet_authentication_requested`.
    """

    digital_card_profile_id: str
    """The digital card profile assigned to this digital card."""

    email: str
    """
    An email address that can be used to contact and verify the cardholder via
    one-time passcode over email.
    """

    phone: str
    """
    A phone number that can be used to contact and verify the cardholder via
    one-time passcode over SMS. Accepts formats like `+14155550123`, `4155550123`,
    `415-555-0123`, or `(415) 555-0123`.
    """


class ReplacementFor(TypedDict, total=False):
    """Details about the Card this Card replaces.

    Supply this when issuing a new Card to take over from an existing one. The replaced Card is not canceled.
    """

    card_id: Required[str]
    """The identifier of the Card being replaced."""

    reason: Required[Literal["expiring", "lost", "stolen", "fraud"]]
    """Why the Card is being replaced.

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
