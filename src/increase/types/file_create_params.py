# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

from .._types import FileTypes

__all__ = ["FileCreateParams"]


class FileCreateParams(TypedDict, total=False):
    file: Required[FileTypes]
    """The file contents.

    This should follow the specifications of
    [RFC 7578](https://datatracker.ietf.org/doc/html/rfc7578) which defines file
    transfers for the multipart/form-data protocol.
    """

    purpose: Required[
        Literal[
            "card_dispute_attachment",
            "check_image_front",
            "check_image_back",
            "mailed_check_image",
            "check_attachment",
            "check_voucher_image",
            "check_signature",
            "form_ss_4",
            "identity_document",
            "loan_application_supplemental_document",
            "other",
            "trust_formation_document",
            "digital_wallet_artwork",
            "digital_wallet_app_icon",
            "physical_card_front",
            "physical_card_carrier",
            "document_request",
            "entity_supplemental_document",
            "unusual_activity_report_attachment",
            "proof_of_authorization_request_submission",
            "checkbook_leading_pages",
        ]
    ]
    """What the File will be used for in Increase's systems.

    - `card_dispute_attachment` - A file to be attached to a Card Dispute. This must
      be a PDF, JPEG, TIFF, or PNG.
    - `check_image_front` - An image of the front of a check, used for check
      deposits.
    - `check_image_back` - An image of the back of a check, used for check deposits.
    - `mailed_check_image` - An image of a check that was mailed to a recipient.
    - `check_attachment` - A document to be printed on an additional page and mailed
      with a check that you've requested Increase print. This must be a PDF whose
      pages are all US letter size and all have the same orientation.
    - `check_voucher_image` - An image to be used as the check voucher image, which
      is printed in the middle of the trifold area of a check. This must be a
      2550x1100 pixel PNG.
    - `check_signature` - A signature image to be printed on a check. This must be a
      1320x120 pixel PNG.
    - `form_ss_4` - IRS Form SS-4.
    - `identity_document` - An image of a government-issued ID.
    - `loan_application_supplemental_document` - A supplemental document for a Loan
      Application.
    - `other` - A file purpose not covered by any of the other cases.
    - `trust_formation_document` - A legal document forming a trust.
    - `digital_wallet_artwork` - A card image to be rendered inside digital wallet
      apps. This must be a 1536x969 pixel PNG with the Visa Brand Mark sized and
      placed as in the digital card template.
    - `digital_wallet_app_icon` - An icon for you app to be rendered inside digital
      wallet apps. This must be a 100x100 pixel PNG.
    - `physical_card_front` - A card image to be printed on the front of a physical
      card. This must be a 2100x1344 pixel PNG with a density of 600 dots per inch
      (DPI) and no other color but black.
    - `physical_card_carrier` - An image representing the entirety of the carrier
      used for a physical card. This must be a 2550x3300 pixel PNG with a density of
      300 dots per inch (DPI) and no other color but black.
    - `document_request` - A document requested by Increase.
    - `entity_supplemental_document` - A supplemental document associated an an
      Entity.
    - `unusual_activity_report_attachment` - An attachment to an Unusual Activity
      Report.
    - `proof_of_authorization_request_submission` - A file containing additional
      evidence for a Proof of Authorization Request Submission.
    - `checkbook_leading_pages` - A document to be printed on pages at the front of
      a Checkbook. This must be a PDF whose pages are all US letter size and all
      have the same orientation.
    """

    description: str
    """The description you choose to give the File."""
