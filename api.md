# Accounts

Types:

```python
from increase.types import Account, BalanceLookup
```

Methods:

- <code title="post /accounts">client.accounts.<a href="./src/increase/resources/accounts.py">create</a>(\*\*<a href="src/increase/types/account_create_params.py">params</a>) -> <a href="./src/increase/types/account.py">Account</a></code>
- <code title="get /accounts/{account_id}">client.accounts.<a href="./src/increase/resources/accounts.py">retrieve</a>(account_id) -> <a href="./src/increase/types/account.py">Account</a></code>
- <code title="patch /accounts/{account_id}">client.accounts.<a href="./src/increase/resources/accounts.py">update</a>(account_id, \*\*<a href="src/increase/types/account_update_params.py">params</a>) -> <a href="./src/increase/types/account.py">Account</a></code>
- <code title="get /accounts">client.accounts.<a href="./src/increase/resources/accounts.py">list</a>(\*\*<a href="src/increase/types/account_list_params.py">params</a>) -> <a href="./src/increase/types/account.py">SyncPage[Account]</a></code>
- <code title="get /accounts/{account_id}/balance">client.accounts.<a href="./src/increase/resources/accounts.py">balance</a>(account_id, \*\*<a href="src/increase/types/account_balance_params.py">params</a>) -> <a href="./src/increase/types/balance_lookup.py">BalanceLookup</a></code>
- <code title="post /accounts/{account_id}/close">client.accounts.<a href="./src/increase/resources/accounts.py">close</a>(account_id) -> <a href="./src/increase/types/account.py">Account</a></code>

# AccountNumbers

Types:

```python
from increase.types import AccountNumber
```

Methods:

- <code title="post /account_numbers">client.account_numbers.<a href="./src/increase/resources/account_numbers.py">create</a>(\*\*<a href="src/increase/types/account_number_create_params.py">params</a>) -> <a href="./src/increase/types/account_number.py">AccountNumber</a></code>
- <code title="get /account_numbers/{account_number_id}">client.account_numbers.<a href="./src/increase/resources/account_numbers.py">retrieve</a>(account_number_id) -> <a href="./src/increase/types/account_number.py">AccountNumber</a></code>
- <code title="patch /account_numbers/{account_number_id}">client.account_numbers.<a href="./src/increase/resources/account_numbers.py">update</a>(account_number_id, \*\*<a href="src/increase/types/account_number_update_params.py">params</a>) -> <a href="./src/increase/types/account_number.py">AccountNumber</a></code>
- <code title="get /account_numbers">client.account_numbers.<a href="./src/increase/resources/account_numbers.py">list</a>(\*\*<a href="src/increase/types/account_number_list_params.py">params</a>) -> <a href="./src/increase/types/account_number.py">SyncPage[AccountNumber]</a></code>

# AccountTransfers

Types:

```python
from increase.types import AccountTransfer
```

Methods:

- <code title="post /account_transfers">client.account_transfers.<a href="./src/increase/resources/account_transfers.py">create</a>(\*\*<a href="src/increase/types/account_transfer_create_params.py">params</a>) -> <a href="./src/increase/types/account_transfer.py">AccountTransfer</a></code>
- <code title="get /account_transfers/{account_transfer_id}">client.account_transfers.<a href="./src/increase/resources/account_transfers.py">retrieve</a>(account_transfer_id) -> <a href="./src/increase/types/account_transfer.py">AccountTransfer</a></code>
- <code title="get /account_transfers">client.account_transfers.<a href="./src/increase/resources/account_transfers.py">list</a>(\*\*<a href="src/increase/types/account_transfer_list_params.py">params</a>) -> <a href="./src/increase/types/account_transfer.py">SyncPage[AccountTransfer]</a></code>
- <code title="post /account_transfers/{account_transfer_id}/approve">client.account_transfers.<a href="./src/increase/resources/account_transfers.py">approve</a>(account_transfer_id) -> <a href="./src/increase/types/account_transfer.py">AccountTransfer</a></code>
- <code title="post /account_transfers/{account_transfer_id}/cancel">client.account_transfers.<a href="./src/increase/resources/account_transfers.py">cancel</a>(account_transfer_id) -> <a href="./src/increase/types/account_transfer.py">AccountTransfer</a></code>

# Cards

Types:

```python
from increase.types import Card, CardDetails, CardDetailsToken, CardIframeURL
```

Methods:

- <code title="post /cards">client.cards.<a href="./src/increase/resources/cards.py">create</a>(\*\*<a href="src/increase/types/card_create_params.py">params</a>) -> <a href="./src/increase/types/card.py">Card</a></code>
- <code title="get /cards/{card_id}">client.cards.<a href="./src/increase/resources/cards.py">retrieve</a>(card_id) -> <a href="./src/increase/types/card.py">Card</a></code>
- <code title="patch /cards/{card_id}">client.cards.<a href="./src/increase/resources/cards.py">update</a>(card_id, \*\*<a href="src/increase/types/card_update_params.py">params</a>) -> <a href="./src/increase/types/card.py">Card</a></code>
- <code title="get /cards">client.cards.<a href="./src/increase/resources/cards.py">list</a>(\*\*<a href="src/increase/types/card_list_params.py">params</a>) -> <a href="./src/increase/types/card.py">SyncPage[Card]</a></code>
- <code title="post /cards/{card_id}/create_details_iframe">client.cards.<a href="./src/increase/resources/cards.py">create_details_iframe</a>(card_id, \*\*<a href="src/increase/types/card_create_details_iframe_params.py">params</a>) -> <a href="./src/increase/types/card_iframe_url.py">CardIframeURL</a></code>
- <code title="post /cards/{card_id}/create_details_token">client.cards.<a href="./src/increase/resources/cards.py">create_details_token</a>(card_id) -> <a href="./src/increase/types/card_details_token.py">CardDetailsToken</a></code>
- <code title="get /cards/{card_id}/details">client.cards.<a href="./src/increase/resources/cards.py">details</a>(card_id) -> <a href="./src/increase/types/card_details.py">CardDetails</a></code>
- <code title="post /cards/{card_id}/renew">client.cards.<a href="./src/increase/resources/cards.py">renew</a>(card_id) -> <a href="./src/increase/types/card.py">Card</a></code>
- <code title="post /cards/{card_id}/update_encrypted_pin">client.cards.<a href="./src/increase/resources/cards.py">update_encrypted_pin</a>(card_id, \*\*<a href="src/increase/types/card_update_encrypted_pin_params.py">params</a>) -> <a href="./src/increase/types/card.py">Card</a></code>
- <code title="post /cards/{card_id}/update_pin">client.cards.<a href="./src/increase/resources/cards.py">update_pin</a>(card_id, \*\*<a href="src/increase/types/card_update_pin_params.py">params</a>) -> <a href="./src/increase/types/card_details.py">CardDetails</a></code>

# CardPayments

Types:

```python
from increase.types import CardPayment
```

Methods:

- <code title="get /card_payments/{card_payment_id}">client.card_payments.<a href="./src/increase/resources/card_payments.py">retrieve</a>(card_payment_id) -> <a href="./src/increase/types/card_payment.py">CardPayment</a></code>
- <code title="get /card_payments">client.card_payments.<a href="./src/increase/resources/card_payments.py">list</a>(\*\*<a href="src/increase/types/card_payment_list_params.py">params</a>) -> <a href="./src/increase/types/card_payment.py">SyncPage[CardPayment]</a></code>

# CardPurchaseSupplements

Types:

```python
from increase.types import CardPurchaseSupplement
```

Methods:

- <code title="get /card_purchase_supplements/{card_purchase_supplement_id}">client.card_purchase_supplements.<a href="./src/increase/resources/card_purchase_supplements.py">retrieve</a>(card_purchase_supplement_id) -> <a href="./src/increase/types/card_purchase_supplement.py">CardPurchaseSupplement</a></code>
- <code title="get /card_purchase_supplements">client.card_purchase_supplements.<a href="./src/increase/resources/card_purchase_supplements.py">list</a>(\*\*<a href="src/increase/types/card_purchase_supplement_list_params.py">params</a>) -> <a href="./src/increase/types/card_purchase_supplement.py">SyncPage[CardPurchaseSupplement]</a></code>

# CardDisputes

Types:

```python
from increase.types import CardDispute
```

Methods:

- <code title="post /card_disputes">client.card_disputes.<a href="./src/increase/resources/card_disputes.py">create</a>(\*\*<a href="src/increase/types/card_dispute_create_params.py">params</a>) -> <a href="./src/increase/types/card_dispute.py">CardDispute</a></code>
- <code title="get /card_disputes/{card_dispute_id}">client.card_disputes.<a href="./src/increase/resources/card_disputes.py">retrieve</a>(card_dispute_id) -> <a href="./src/increase/types/card_dispute.py">CardDispute</a></code>
- <code title="get /card_disputes">client.card_disputes.<a href="./src/increase/resources/card_disputes.py">list</a>(\*\*<a href="src/increase/types/card_dispute_list_params.py">params</a>) -> <a href="./src/increase/types/card_dispute.py">SyncPage[CardDispute]</a></code>
- <code title="post /card_disputes/{card_dispute_id}/provide_provisional_credit">client.card_disputes.<a href="./src/increase/resources/card_disputes.py">provide_provisional_credit</a>(card_dispute_id) -> <a href="./src/increase/types/card_dispute.py">CardDispute</a></code>
- <code title="post /card_disputes/{card_dispute_id}/reverse_provisional_credit">client.card_disputes.<a href="./src/increase/resources/card_disputes.py">reverse_provisional_credit</a>(card_dispute_id) -> <a href="./src/increase/types/card_dispute.py">CardDispute</a></code>
- <code title="post /card_disputes/{card_dispute_id}/submit_user_submission">client.card_disputes.<a href="./src/increase/resources/card_disputes.py">submit_user_submission</a>(card_dispute_id, \*\*<a href="src/increase/types/card_dispute_submit_user_submission_params.py">params</a>) -> <a href="./src/increase/types/card_dispute.py">CardDispute</a></code>
- <code title="post /card_disputes/{card_dispute_id}/withdraw">client.card_disputes.<a href="./src/increase/resources/card_disputes.py">withdraw</a>(card_dispute_id, \*\*<a href="src/increase/types/card_dispute_withdraw_params.py">params</a>) -> <a href="./src/increase/types/card_dispute.py">CardDispute</a></code>

# PhysicalCards

Types:

```python
from increase.types import PhysicalCard
```

Methods:

- <code title="post /physical_cards">client.physical_cards.<a href="./src/increase/resources/physical_cards.py">create</a>(\*\*<a href="src/increase/types/physical_card_create_params.py">params</a>) -> <a href="./src/increase/types/physical_card.py">PhysicalCard</a></code>
- <code title="get /physical_cards/{physical_card_id}">client.physical_cards.<a href="./src/increase/resources/physical_cards.py">retrieve</a>(physical_card_id) -> <a href="./src/increase/types/physical_card.py">PhysicalCard</a></code>
- <code title="patch /physical_cards/{physical_card_id}">client.physical_cards.<a href="./src/increase/resources/physical_cards.py">update</a>(physical_card_id, \*\*<a href="src/increase/types/physical_card_update_params.py">params</a>) -> <a href="./src/increase/types/physical_card.py">PhysicalCard</a></code>
- <code title="get /physical_cards">client.physical_cards.<a href="./src/increase/resources/physical_cards.py">list</a>(\*\*<a href="src/increase/types/physical_card_list_params.py">params</a>) -> <a href="./src/increase/types/physical_card.py">SyncPage[PhysicalCard]</a></code>

# DigitalCardProfiles

Types:

```python
from increase.types import DigitalCardProfile
```

Methods:

- <code title="post /digital_card_profiles">client.digital_card_profiles.<a href="./src/increase/resources/digital_card_profiles.py">create</a>(\*\*<a href="src/increase/types/digital_card_profile_create_params.py">params</a>) -> <a href="./src/increase/types/digital_card_profile.py">DigitalCardProfile</a></code>
- <code title="get /digital_card_profiles/{digital_card_profile_id}">client.digital_card_profiles.<a href="./src/increase/resources/digital_card_profiles.py">retrieve</a>(digital_card_profile_id) -> <a href="./src/increase/types/digital_card_profile.py">DigitalCardProfile</a></code>
- <code title="get /digital_card_profiles">client.digital_card_profiles.<a href="./src/increase/resources/digital_card_profiles.py">list</a>(\*\*<a href="src/increase/types/digital_card_profile_list_params.py">params</a>) -> <a href="./src/increase/types/digital_card_profile.py">SyncPage[DigitalCardProfile]</a></code>
- <code title="post /digital_card_profiles/{digital_card_profile_id}/archive">client.digital_card_profiles.<a href="./src/increase/resources/digital_card_profiles.py">archive</a>(digital_card_profile_id) -> <a href="./src/increase/types/digital_card_profile.py">DigitalCardProfile</a></code>
- <code title="post /digital_card_profiles/{digital_card_profile_id}/clone">client.digital_card_profiles.<a href="./src/increase/resources/digital_card_profiles.py">clone</a>(digital_card_profile_id, \*\*<a href="src/increase/types/digital_card_profile_clone_params.py">params</a>) -> <a href="./src/increase/types/digital_card_profile.py">DigitalCardProfile</a></code>

# PhysicalCardProfiles

Types:

```python
from increase.types import PhysicalCardProfile
```

Methods:

- <code title="post /physical_card_profiles">client.physical_card_profiles.<a href="./src/increase/resources/physical_card_profiles.py">create</a>(\*\*<a href="src/increase/types/physical_card_profile_create_params.py">params</a>) -> <a href="./src/increase/types/physical_card_profile.py">PhysicalCardProfile</a></code>
- <code title="get /physical_card_profiles/{physical_card_profile_id}">client.physical_card_profiles.<a href="./src/increase/resources/physical_card_profiles.py">retrieve</a>(physical_card_profile_id) -> <a href="./src/increase/types/physical_card_profile.py">PhysicalCardProfile</a></code>
- <code title="get /physical_card_profiles">client.physical_card_profiles.<a href="./src/increase/resources/physical_card_profiles.py">list</a>(\*\*<a href="src/increase/types/physical_card_profile_list_params.py">params</a>) -> <a href="./src/increase/types/physical_card_profile.py">SyncPage[PhysicalCardProfile]</a></code>
- <code title="post /physical_card_profiles/{physical_card_profile_id}/archive">client.physical_card_profiles.<a href="./src/increase/resources/physical_card_profiles.py">archive</a>(physical_card_profile_id) -> <a href="./src/increase/types/physical_card_profile.py">PhysicalCardProfile</a></code>
- <code title="post /physical_card_profiles/{physical_card_profile_id}/clone">client.physical_card_profiles.<a href="./src/increase/resources/physical_card_profiles.py">clone</a>(physical_card_profile_id, \*\*<a href="src/increase/types/physical_card_profile_clone_params.py">params</a>) -> <a href="./src/increase/types/physical_card_profile.py">PhysicalCardProfile</a></code>

# DigitalWalletTokens

Types:

```python
from increase.types import DigitalWalletToken
```

Methods:

- <code title="get /digital_wallet_tokens/{digital_wallet_token_id}">client.digital_wallet_tokens.<a href="./src/increase/resources/digital_wallet_tokens.py">retrieve</a>(digital_wallet_token_id) -> <a href="./src/increase/types/digital_wallet_token.py">DigitalWalletToken</a></code>
- <code title="get /digital_wallet_tokens">client.digital_wallet_tokens.<a href="./src/increase/resources/digital_wallet_tokens.py">list</a>(\*\*<a href="src/increase/types/digital_wallet_token_list_params.py">params</a>) -> <a href="./src/increase/types/digital_wallet_token.py">SyncPage[DigitalWalletToken]</a></code>
- <code title="post /digital_wallet_tokens/{digital_wallet_token_id}/transition">client.digital_wallet_tokens.<a href="./src/increase/resources/digital_wallet_tokens.py">transition</a>(digital_wallet_token_id, \*\*<a href="src/increase/types/digital_wallet_token_transition_params.py">params</a>) -> <a href="./src/increase/types/digital_wallet_token.py">DigitalWalletToken</a></code>

# DigitalWalletTokenRequests

Types:

```python
from increase.types import DigitalWalletTokenRequest
```

Methods:

- <code title="get /digital_wallet_token_requests/{digital_wallet_token_request_id}">client.digital_wallet_token_requests.<a href="./src/increase/resources/digital_wallet_token_requests.py">retrieve</a>(digital_wallet_token_request_id) -> <a href="./src/increase/types/digital_wallet_token_request.py">DigitalWalletTokenRequest</a></code>
- <code title="get /digital_wallet_token_requests">client.digital_wallet_token_requests.<a href="./src/increase/resources/digital_wallet_token_requests.py">list</a>(\*\*<a href="src/increase/types/digital_wallet_token_request_list_params.py">params</a>) -> <a href="./src/increase/types/digital_wallet_token_request.py">SyncPage[DigitalWalletTokenRequest]</a></code>

# Transactions

Types:

```python
from increase.types import Transaction
```

Methods:

- <code title="get /transactions/{transaction_id}">client.transactions.<a href="./src/increase/resources/transactions.py">retrieve</a>(transaction_id) -> <a href="./src/increase/types/transaction.py">Transaction</a></code>
- <code title="get /transactions">client.transactions.<a href="./src/increase/resources/transactions.py">list</a>(\*\*<a href="src/increase/types/transaction_list_params.py">params</a>) -> <a href="./src/increase/types/transaction.py">SyncPage[Transaction]</a></code>

# PendingTransactions

Types:

```python
from increase.types import PendingTransaction
```

Methods:

- <code title="post /pending_transactions">client.pending_transactions.<a href="./src/increase/resources/pending_transactions.py">create</a>(\*\*<a href="src/increase/types/pending_transaction_create_params.py">params</a>) -> <a href="./src/increase/types/pending_transaction.py">PendingTransaction</a></code>
- <code title="get /pending_transactions/{pending_transaction_id}">client.pending_transactions.<a href="./src/increase/resources/pending_transactions.py">retrieve</a>(pending_transaction_id) -> <a href="./src/increase/types/pending_transaction.py">PendingTransaction</a></code>
- <code title="get /pending_transactions">client.pending_transactions.<a href="./src/increase/resources/pending_transactions.py">list</a>(\*\*<a href="src/increase/types/pending_transaction_list_params.py">params</a>) -> <a href="./src/increase/types/pending_transaction.py">SyncPage[PendingTransaction]</a></code>
- <code title="post /pending_transactions/{pending_transaction_id}/release">client.pending_transactions.<a href="./src/increase/resources/pending_transactions.py">release</a>(pending_transaction_id) -> <a href="./src/increase/types/pending_transaction.py">PendingTransaction</a></code>

# DeclinedTransactions

Types:

```python
from increase.types import DeclinedTransaction
```

Methods:

- <code title="get /declined_transactions/{declined_transaction_id}">client.declined_transactions.<a href="./src/increase/resources/declined_transactions.py">retrieve</a>(declined_transaction_id) -> <a href="./src/increase/types/declined_transaction.py">DeclinedTransaction</a></code>
- <code title="get /declined_transactions">client.declined_transactions.<a href="./src/increase/resources/declined_transactions.py">list</a>(\*\*<a href="src/increase/types/declined_transaction_list_params.py">params</a>) -> <a href="./src/increase/types/declined_transaction.py">SyncPage[DeclinedTransaction]</a></code>

# ACHTransfers

Types:

```python
from increase.types import ACHTransfer
```

Methods:

- <code title="post /ach_transfers">client.ach_transfers.<a href="./src/increase/resources/ach_transfers.py">create</a>(\*\*<a href="src/increase/types/ach_transfer_create_params.py">params</a>) -> <a href="./src/increase/types/ach_transfer.py">ACHTransfer</a></code>
- <code title="get /ach_transfers/{ach_transfer_id}">client.ach_transfers.<a href="./src/increase/resources/ach_transfers.py">retrieve</a>(ach_transfer_id) -> <a href="./src/increase/types/ach_transfer.py">ACHTransfer</a></code>
- <code title="get /ach_transfers">client.ach_transfers.<a href="./src/increase/resources/ach_transfers.py">list</a>(\*\*<a href="src/increase/types/ach_transfer_list_params.py">params</a>) -> <a href="./src/increase/types/ach_transfer.py">SyncPage[ACHTransfer]</a></code>
- <code title="post /ach_transfers/{ach_transfer_id}/approve">client.ach_transfers.<a href="./src/increase/resources/ach_transfers.py">approve</a>(ach_transfer_id) -> <a href="./src/increase/types/ach_transfer.py">ACHTransfer</a></code>
- <code title="post /ach_transfers/{ach_transfer_id}/cancel">client.ach_transfers.<a href="./src/increase/resources/ach_transfers.py">cancel</a>(ach_transfer_id) -> <a href="./src/increase/types/ach_transfer.py">ACHTransfer</a></code>

# InboundACHTransfers

Types:

```python
from increase.types import InboundACHTransfer
```

Methods:

- <code title="get /inbound_ach_transfers/{inbound_ach_transfer_id}">client.inbound_ach_transfers.<a href="./src/increase/resources/inbound_ach_transfers.py">retrieve</a>(inbound_ach_transfer_id) -> <a href="./src/increase/types/inbound_ach_transfer.py">InboundACHTransfer</a></code>
- <code title="get /inbound_ach_transfers">client.inbound_ach_transfers.<a href="./src/increase/resources/inbound_ach_transfers.py">list</a>(\*\*<a href="src/increase/types/inbound_ach_transfer_list_params.py">params</a>) -> <a href="./src/increase/types/inbound_ach_transfer.py">SyncPage[InboundACHTransfer]</a></code>
- <code title="post /inbound_ach_transfers/{inbound_ach_transfer_id}/create_notification_of_change">client.inbound_ach_transfers.<a href="./src/increase/resources/inbound_ach_transfers.py">create_notification_of_change</a>(inbound_ach_transfer_id, \*\*<a href="src/increase/types/inbound_ach_transfer_create_notification_of_change_params.py">params</a>) -> <a href="./src/increase/types/inbound_ach_transfer.py">InboundACHTransfer</a></code>
- <code title="post /inbound_ach_transfers/{inbound_ach_transfer_id}/decline">client.inbound_ach_transfers.<a href="./src/increase/resources/inbound_ach_transfers.py">decline</a>(inbound_ach_transfer_id, \*\*<a href="src/increase/types/inbound_ach_transfer_decline_params.py">params</a>) -> <a href="./src/increase/types/inbound_ach_transfer.py">InboundACHTransfer</a></code>
- <code title="post /inbound_ach_transfers/{inbound_ach_transfer_id}/transfer_return">client.inbound_ach_transfers.<a href="./src/increase/resources/inbound_ach_transfers.py">transfer_return</a>(inbound_ach_transfer_id, \*\*<a href="src/increase/types/inbound_ach_transfer_transfer_return_params.py">params</a>) -> <a href="./src/increase/types/inbound_ach_transfer.py">InboundACHTransfer</a></code>

# ACHPrenotifications

Types:

```python
from increase.types import ACHPrenotification
```

Methods:

- <code title="post /ach_prenotifications">client.ach_prenotifications.<a href="./src/increase/resources/ach_prenotifications.py">create</a>(\*\*<a href="src/increase/types/ach_prenotification_create_params.py">params</a>) -> <a href="./src/increase/types/ach_prenotification.py">ACHPrenotification</a></code>
- <code title="get /ach_prenotifications/{ach_prenotification_id}">client.ach_prenotifications.<a href="./src/increase/resources/ach_prenotifications.py">retrieve</a>(ach_prenotification_id) -> <a href="./src/increase/types/ach_prenotification.py">ACHPrenotification</a></code>
- <code title="get /ach_prenotifications">client.ach_prenotifications.<a href="./src/increase/resources/ach_prenotifications.py">list</a>(\*\*<a href="src/increase/types/ach_prenotification_list_params.py">params</a>) -> <a href="./src/increase/types/ach_prenotification.py">SyncPage[ACHPrenotification]</a></code>

# WireTransfers

Types:

```python
from increase.types import WireTransfer
```

Methods:

- <code title="post /wire_transfers">client.wire_transfers.<a href="./src/increase/resources/wire_transfers.py">create</a>(\*\*<a href="src/increase/types/wire_transfer_create_params.py">params</a>) -> <a href="./src/increase/types/wire_transfer.py">WireTransfer</a></code>
- <code title="get /wire_transfers/{wire_transfer_id}">client.wire_transfers.<a href="./src/increase/resources/wire_transfers.py">retrieve</a>(wire_transfer_id) -> <a href="./src/increase/types/wire_transfer.py">WireTransfer</a></code>
- <code title="get /wire_transfers">client.wire_transfers.<a href="./src/increase/resources/wire_transfers.py">list</a>(\*\*<a href="src/increase/types/wire_transfer_list_params.py">params</a>) -> <a href="./src/increase/types/wire_transfer.py">SyncPage[WireTransfer]</a></code>
- <code title="post /wire_transfers/{wire_transfer_id}/approve">client.wire_transfers.<a href="./src/increase/resources/wire_transfers.py">approve</a>(wire_transfer_id) -> <a href="./src/increase/types/wire_transfer.py">WireTransfer</a></code>
- <code title="post /wire_transfers/{wire_transfer_id}/cancel">client.wire_transfers.<a href="./src/increase/resources/wire_transfers.py">cancel</a>(wire_transfer_id) -> <a href="./src/increase/types/wire_transfer.py">WireTransfer</a></code>

# InboundWireTransfers

Types:

```python
from increase.types import InboundWireTransfer
```

Methods:

- <code title="get /inbound_wire_transfers/{inbound_wire_transfer_id}">client.inbound_wire_transfers.<a href="./src/increase/resources/inbound_wire_transfers.py">retrieve</a>(inbound_wire_transfer_id) -> <a href="./src/increase/types/inbound_wire_transfer.py">InboundWireTransfer</a></code>
- <code title="get /inbound_wire_transfers">client.inbound_wire_transfers.<a href="./src/increase/resources/inbound_wire_transfers.py">list</a>(\*\*<a href="src/increase/types/inbound_wire_transfer_list_params.py">params</a>) -> <a href="./src/increase/types/inbound_wire_transfer.py">SyncPage[InboundWireTransfer]</a></code>
- <code title="post /inbound_wire_transfers/{inbound_wire_transfer_id}/reverse">client.inbound_wire_transfers.<a href="./src/increase/resources/inbound_wire_transfers.py">reverse</a>(inbound_wire_transfer_id, \*\*<a href="src/increase/types/inbound_wire_transfer_reverse_params.py">params</a>) -> <a href="./src/increase/types/inbound_wire_transfer.py">InboundWireTransfer</a></code>

# WireDrawdownRequests

Types:

```python
from increase.types import WireDrawdownRequest
```

Methods:

- <code title="post /wire_drawdown_requests">client.wire_drawdown_requests.<a href="./src/increase/resources/wire_drawdown_requests.py">create</a>(\*\*<a href="src/increase/types/wire_drawdown_request_create_params.py">params</a>) -> <a href="./src/increase/types/wire_drawdown_request.py">WireDrawdownRequest</a></code>
- <code title="get /wire_drawdown_requests/{wire_drawdown_request_id}">client.wire_drawdown_requests.<a href="./src/increase/resources/wire_drawdown_requests.py">retrieve</a>(wire_drawdown_request_id) -> <a href="./src/increase/types/wire_drawdown_request.py">WireDrawdownRequest</a></code>
- <code title="get /wire_drawdown_requests">client.wire_drawdown_requests.<a href="./src/increase/resources/wire_drawdown_requests.py">list</a>(\*\*<a href="src/increase/types/wire_drawdown_request_list_params.py">params</a>) -> <a href="./src/increase/types/wire_drawdown_request.py">SyncPage[WireDrawdownRequest]</a></code>

# InboundWireDrawdownRequests

Types:

```python
from increase.types import InboundWireDrawdownRequest
```

Methods:

- <code title="get /inbound_wire_drawdown_requests/{inbound_wire_drawdown_request_id}">client.inbound_wire_drawdown_requests.<a href="./src/increase/resources/inbound_wire_drawdown_requests.py">retrieve</a>(inbound_wire_drawdown_request_id) -> <a href="./src/increase/types/inbound_wire_drawdown_request.py">InboundWireDrawdownRequest</a></code>
- <code title="get /inbound_wire_drawdown_requests">client.inbound_wire_drawdown_requests.<a href="./src/increase/resources/inbound_wire_drawdown_requests.py">list</a>(\*\*<a href="src/increase/types/inbound_wire_drawdown_request_list_params.py">params</a>) -> <a href="./src/increase/types/inbound_wire_drawdown_request.py">SyncPage[InboundWireDrawdownRequest]</a></code>

# CheckTransfers

Types:

```python
from increase.types import CheckTransfer
```

Methods:

- <code title="post /check_transfers">client.check_transfers.<a href="./src/increase/resources/check_transfers.py">create</a>(\*\*<a href="src/increase/types/check_transfer_create_params.py">params</a>) -> <a href="./src/increase/types/check_transfer.py">CheckTransfer</a></code>
- <code title="get /check_transfers/{check_transfer_id}">client.check_transfers.<a href="./src/increase/resources/check_transfers.py">retrieve</a>(check_transfer_id) -> <a href="./src/increase/types/check_transfer.py">CheckTransfer</a></code>
- <code title="get /check_transfers">client.check_transfers.<a href="./src/increase/resources/check_transfers.py">list</a>(\*\*<a href="src/increase/types/check_transfer_list_params.py">params</a>) -> <a href="./src/increase/types/check_transfer.py">SyncPage[CheckTransfer]</a></code>
- <code title="post /check_transfers/{check_transfer_id}/approve">client.check_transfers.<a href="./src/increase/resources/check_transfers.py">approve</a>(check_transfer_id) -> <a href="./src/increase/types/check_transfer.py">CheckTransfer</a></code>
- <code title="post /check_transfers/{check_transfer_id}/cancel">client.check_transfers.<a href="./src/increase/resources/check_transfers.py">cancel</a>(check_transfer_id) -> <a href="./src/increase/types/check_transfer.py">CheckTransfer</a></code>
- <code title="post /check_transfers/{check_transfer_id}/stop_payment">client.check_transfers.<a href="./src/increase/resources/check_transfers.py">stop_payment</a>(check_transfer_id, \*\*<a href="src/increase/types/check_transfer_stop_payment_params.py">params</a>) -> <a href="./src/increase/types/check_transfer.py">CheckTransfer</a></code>

# Checkbooks

Types:

```python
from increase.types import Checkbook
```

Methods:

- <code title="post /checkbooks">client.checkbooks.<a href="./src/increase/resources/checkbooks.py">create</a>(\*\*<a href="src/increase/types/checkbook_create_params.py">params</a>) -> <a href="./src/increase/types/checkbook.py">Checkbook</a></code>
- <code title="get /checkbooks/{checkbook_id}">client.checkbooks.<a href="./src/increase/resources/checkbooks.py">retrieve</a>(checkbook_id) -> <a href="./src/increase/types/checkbook.py">Checkbook</a></code>
- <code title="get /checkbooks">client.checkbooks.<a href="./src/increase/resources/checkbooks.py">list</a>(\*\*<a href="src/increase/types/checkbook_list_params.py">params</a>) -> <a href="./src/increase/types/checkbook.py">SyncPage[Checkbook]</a></code>
- <code title="post /checkbooks/{checkbook_id}/stop">client.checkbooks.<a href="./src/increase/resources/checkbooks.py">stop</a>(checkbook_id) -> <a href="./src/increase/types/checkbook.py">Checkbook</a></code>

# CheckbookChecks

Types:

```python
from increase.types import CheckbookCheck
```

Methods:

- <code title="get /checkbook_checks/{checkbook_check_id}">client.checkbook_checks.<a href="./src/increase/resources/checkbook_checks.py">retrieve</a>(checkbook_check_id) -> <a href="./src/increase/types/checkbook_check.py">CheckbookCheck</a></code>
- <code title="get /checkbook_checks">client.checkbook_checks.<a href="./src/increase/resources/checkbook_checks.py">list</a>(\*\*<a href="src/increase/types/checkbook_check_list_params.py">params</a>) -> <a href="./src/increase/types/checkbook_check.py">SyncPage[CheckbookCheck]</a></code>
- <code title="post /checkbook_checks/{checkbook_check_id}/stop">client.checkbook_checks.<a href="./src/increase/resources/checkbook_checks.py">stop</a>(checkbook_check_id) -> <a href="./src/increase/types/checkbook_check.py">CheckbookCheck</a></code>

# InboundCheckDeposits

Types:

```python
from increase.types import InboundCheckDeposit
```

Methods:

- <code title="get /inbound_check_deposits/{inbound_check_deposit_id}">client.inbound_check_deposits.<a href="./src/increase/resources/inbound_check_deposits.py">retrieve</a>(inbound_check_deposit_id) -> <a href="./src/increase/types/inbound_check_deposit.py">InboundCheckDeposit</a></code>
- <code title="get /inbound_check_deposits">client.inbound_check_deposits.<a href="./src/increase/resources/inbound_check_deposits.py">list</a>(\*\*<a href="src/increase/types/inbound_check_deposit_list_params.py">params</a>) -> <a href="./src/increase/types/inbound_check_deposit.py">SyncPage[InboundCheckDeposit]</a></code>
- <code title="post /inbound_check_deposits/{inbound_check_deposit_id}/decline">client.inbound_check_deposits.<a href="./src/increase/resources/inbound_check_deposits.py">decline</a>(inbound_check_deposit_id) -> <a href="./src/increase/types/inbound_check_deposit.py">InboundCheckDeposit</a></code>
- <code title="post /inbound_check_deposits/{inbound_check_deposit_id}/return">client.inbound*check_deposits.<a href="./src/increase/resources/inbound_check_deposits.py">return*</a>(inbound_check_deposit_id, \*\*<a href="src/increase/types/inbound_check_deposit_return_params.py">params</a>) -> <a href="./src/increase/types/inbound_check_deposit.py">InboundCheckDeposit</a></code>

# RealTimePaymentsTransfers

Types:

```python
from increase.types import RealTimePaymentsTransfer
```

Methods:

- <code title="post /real_time_payments_transfers">client.real_time_payments_transfers.<a href="./src/increase/resources/real_time_payments_transfers.py">create</a>(\*\*<a href="src/increase/types/real_time_payments_transfer_create_params.py">params</a>) -> <a href="./src/increase/types/real_time_payments_transfer.py">RealTimePaymentsTransfer</a></code>
- <code title="get /real_time_payments_transfers/{real_time_payments_transfer_id}">client.real_time_payments_transfers.<a href="./src/increase/resources/real_time_payments_transfers.py">retrieve</a>(real_time_payments_transfer_id) -> <a href="./src/increase/types/real_time_payments_transfer.py">RealTimePaymentsTransfer</a></code>
- <code title="get /real_time_payments_transfers">client.real_time_payments_transfers.<a href="./src/increase/resources/real_time_payments_transfers.py">list</a>(\*\*<a href="src/increase/types/real_time_payments_transfer_list_params.py">params</a>) -> <a href="./src/increase/types/real_time_payments_transfer.py">SyncPage[RealTimePaymentsTransfer]</a></code>
- <code title="post /real_time_payments_transfers/{real_time_payments_transfer_id}/approve">client.real_time_payments_transfers.<a href="./src/increase/resources/real_time_payments_transfers.py">approve</a>(real_time_payments_transfer_id) -> <a href="./src/increase/types/real_time_payments_transfer.py">RealTimePaymentsTransfer</a></code>
- <code title="post /real_time_payments_transfers/{real_time_payments_transfer_id}/cancel">client.real_time_payments_transfers.<a href="./src/increase/resources/real_time_payments_transfers.py">cancel</a>(real_time_payments_transfer_id) -> <a href="./src/increase/types/real_time_payments_transfer.py">RealTimePaymentsTransfer</a></code>

# InboundRealTimePaymentsTransfers

Types:

```python
from increase.types import InboundRealTimePaymentsTransfer
```

Methods:

- <code title="get /inbound_real_time_payments_transfers/{inbound_real_time_payments_transfer_id}">client.inbound_real_time_payments_transfers.<a href="./src/increase/resources/inbound_real_time_payments_transfers.py">retrieve</a>(inbound_real_time_payments_transfer_id) -> <a href="./src/increase/types/inbound_real_time_payments_transfer.py">InboundRealTimePaymentsTransfer</a></code>
- <code title="get /inbound_real_time_payments_transfers">client.inbound_real_time_payments_transfers.<a href="./src/increase/resources/inbound_real_time_payments_transfers.py">list</a>(\*\*<a href="src/increase/types/inbound_real_time_payments_transfer_list_params.py">params</a>) -> <a href="./src/increase/types/inbound_real_time_payments_transfer.py">SyncPage[InboundRealTimePaymentsTransfer]</a></code>
- <code title="post /inbound_real_time_payments_transfers/{inbound_real_time_payments_transfer_id}/return">client.inbound*real_time_payments_transfers.<a href="./src/increase/resources/inbound_real_time_payments_transfers.py">return*</a>(inbound_real_time_payments_transfer_id, \*\*<a href="src/increase/types/inbound_real_time_payments_transfer_return_params.py">params</a>) -> <a href="./src/increase/types/real_time_payments_transfer.py">RealTimePaymentsTransfer</a></code>

# RealTimePaymentsRequestsForPayment

Types:

```python
from increase.types import RealTimePaymentsRequestForPayment
```

Methods:

- <code title="post /real_time_payments_requests_for_payment">client.real_time_payments_requests_for_payment.<a href="./src/increase/resources/real_time_payments_requests_for_payment.py">create</a>(\*\*<a href="src/increase/types/real_time_payments_requests_for_payment_create_params.py">params</a>) -> <a href="./src/increase/types/real_time_payments_request_for_payment.py">RealTimePaymentsRequestForPayment</a></code>
- <code title="get /real_time_payments_requests_for_payment/{real_time_payments_request_for_payment_id}">client.real_time_payments_requests_for_payment.<a href="./src/increase/resources/real_time_payments_requests_for_payment.py">retrieve</a>(real_time_payments_request_for_payment_id) -> <a href="./src/increase/types/real_time_payments_request_for_payment.py">RealTimePaymentsRequestForPayment</a></code>
- <code title="get /real_time_payments_requests_for_payment">client.real_time_payments_requests_for_payment.<a href="./src/increase/resources/real_time_payments_requests_for_payment.py">list</a>(\*\*<a href="src/increase/types/real_time_payments_requests_for_payment_list_params.py">params</a>) -> <a href="./src/increase/types/real_time_payments_request_for_payment.py">SyncPage[RealTimePaymentsRequestForPayment]</a></code>
- <code title="post /real_time_payments_requests_for_payment/{real_time_payments_request_for_payment_id}/cancel">client.real_time_payments_requests_for_payment.<a href="./src/increase/resources/real_time_payments_requests_for_payment.py">cancel</a>(real_time_payments_request_for_payment_id, \*\*<a href="src/increase/types/real_time_payments_requests_for_payment_cancel_params.py">params</a>) -> <a href="./src/increase/types/real_time_payments_request_for_payment.py">RealTimePaymentsRequestForPayment</a></code>

# InboundRealTimePaymentsRequestsForPayment

Types:

```python
from increase.types import InboundRealTimePaymentsRequestForPayment
```

Methods:

- <code title="get /inbound_real_time_payments_requests_for_payment/{inbound_real_time_payments_request_for_payment_id}">client.inbound_real_time_payments_requests_for_payment.<a href="./src/increase/resources/inbound_real_time_payments_requests_for_payment.py">retrieve</a>(inbound_real_time_payments_request_for_payment_id) -> <a href="./src/increase/types/inbound_real_time_payments_request_for_payment.py">InboundRealTimePaymentsRequestForPayment</a></code>
- <code title="get /inbound_real_time_payments_requests_for_payment">client.inbound_real_time_payments_requests_for_payment.<a href="./src/increase/resources/inbound_real_time_payments_requests_for_payment.py">list</a>(\*\*<a href="src/increase/types/inbound_real_time_payments_requests_for_payment_list_params.py">params</a>) -> <a href="./src/increase/types/inbound_real_time_payments_request_for_payment.py">SyncPage[InboundRealTimePaymentsRequestForPayment]</a></code>

# FednowTransfers

Types:

```python
from increase.types import FednowTransfer
```

Methods:

- <code title="post /fednow_transfers">client.fednow_transfers.<a href="./src/increase/resources/fednow_transfers.py">create</a>(\*\*<a href="src/increase/types/fednow_transfer_create_params.py">params</a>) -> <a href="./src/increase/types/fednow_transfer.py">FednowTransfer</a></code>
- <code title="get /fednow_transfers/{fednow_transfer_id}">client.fednow_transfers.<a href="./src/increase/resources/fednow_transfers.py">retrieve</a>(fednow_transfer_id) -> <a href="./src/increase/types/fednow_transfer.py">FednowTransfer</a></code>
- <code title="get /fednow_transfers">client.fednow_transfers.<a href="./src/increase/resources/fednow_transfers.py">list</a>(\*\*<a href="src/increase/types/fednow_transfer_list_params.py">params</a>) -> <a href="./src/increase/types/fednow_transfer.py">SyncPage[FednowTransfer]</a></code>
- <code title="post /fednow_transfers/{fednow_transfer_id}/approve">client.fednow_transfers.<a href="./src/increase/resources/fednow_transfers.py">approve</a>(fednow_transfer_id) -> <a href="./src/increase/types/fednow_transfer.py">FednowTransfer</a></code>
- <code title="post /fednow_transfers/{fednow_transfer_id}/cancel">client.fednow_transfers.<a href="./src/increase/resources/fednow_transfers.py">cancel</a>(fednow_transfer_id) -> <a href="./src/increase/types/fednow_transfer.py">FednowTransfer</a></code>

# InboundFednowTransfers

Types:

```python
from increase.types import InboundFednowTransfer
```

Methods:

- <code title="get /inbound_fednow_transfers/{inbound_fednow_transfer_id}">client.inbound_fednow_transfers.<a href="./src/increase/resources/inbound_fednow_transfers.py">retrieve</a>(inbound_fednow_transfer_id) -> <a href="./src/increase/types/inbound_fednow_transfer.py">InboundFednowTransfer</a></code>
- <code title="get /inbound_fednow_transfers">client.inbound_fednow_transfers.<a href="./src/increase/resources/inbound_fednow_transfers.py">list</a>(\*\*<a href="src/increase/types/inbound_fednow_transfer_list_params.py">params</a>) -> <a href="./src/increase/types/inbound_fednow_transfer.py">SyncPage[InboundFednowTransfer]</a></code>

# SwiftTransfers

Types:

```python
from increase.types import SwiftTransfer
```

Methods:

- <code title="post /swift_transfers">client.swift_transfers.<a href="./src/increase/resources/swift_transfers.py">create</a>(\*\*<a href="src/increase/types/swift_transfer_create_params.py">params</a>) -> <a href="./src/increase/types/swift_transfer.py">SwiftTransfer</a></code>
- <code title="get /swift_transfers/{swift_transfer_id}">client.swift_transfers.<a href="./src/increase/resources/swift_transfers.py">retrieve</a>(swift_transfer_id) -> <a href="./src/increase/types/swift_transfer.py">SwiftTransfer</a></code>
- <code title="get /swift_transfers">client.swift_transfers.<a href="./src/increase/resources/swift_transfers.py">list</a>(\*\*<a href="src/increase/types/swift_transfer_list_params.py">params</a>) -> <a href="./src/increase/types/swift_transfer.py">SyncPage[SwiftTransfer]</a></code>
- <code title="post /swift_transfers/{swift_transfer_id}/approve">client.swift_transfers.<a href="./src/increase/resources/swift_transfers.py">approve</a>(swift_transfer_id) -> <a href="./src/increase/types/swift_transfer.py">SwiftTransfer</a></code>
- <code title="post /swift_transfers/{swift_transfer_id}/cancel">client.swift_transfers.<a href="./src/increase/resources/swift_transfers.py">cancel</a>(swift_transfer_id) -> <a href="./src/increase/types/swift_transfer.py">SwiftTransfer</a></code>

# CheckDeposits

Types:

```python
from increase.types import CheckDeposit
```

Methods:

- <code title="post /check_deposits">client.check_deposits.<a href="./src/increase/resources/check_deposits.py">create</a>(\*\*<a href="src/increase/types/check_deposit_create_params.py">params</a>) -> <a href="./src/increase/types/check_deposit.py">CheckDeposit</a></code>
- <code title="get /check_deposits/{check_deposit_id}">client.check_deposits.<a href="./src/increase/resources/check_deposits.py">retrieve</a>(check_deposit_id) -> <a href="./src/increase/types/check_deposit.py">CheckDeposit</a></code>
- <code title="get /check_deposits">client.check_deposits.<a href="./src/increase/resources/check_deposits.py">list</a>(\*\*<a href="src/increase/types/check_deposit_list_params.py">params</a>) -> <a href="./src/increase/types/check_deposit.py">SyncPage[CheckDeposit]</a></code>

# LockboxAddresses

Types:

```python
from increase.types import LockboxAddress
```

Methods:

- <code title="post /lockbox_addresses">client.lockbox_addresses.<a href="./src/increase/resources/lockbox_addresses.py">create</a>(\*\*<a href="src/increase/types/lockbox_address_create_params.py">params</a>) -> <a href="./src/increase/types/lockbox_address.py">LockboxAddress</a></code>
- <code title="get /lockbox_addresses/{lockbox_address_id}">client.lockbox_addresses.<a href="./src/increase/resources/lockbox_addresses.py">retrieve</a>(lockbox_address_id) -> <a href="./src/increase/types/lockbox_address.py">LockboxAddress</a></code>
- <code title="patch /lockbox_addresses/{lockbox_address_id}">client.lockbox_addresses.<a href="./src/increase/resources/lockbox_addresses.py">update</a>(lockbox_address_id, \*\*<a href="src/increase/types/lockbox_address_update_params.py">params</a>) -> <a href="./src/increase/types/lockbox_address.py">LockboxAddress</a></code>
- <code title="get /lockbox_addresses">client.lockbox_addresses.<a href="./src/increase/resources/lockbox_addresses.py">list</a>(\*\*<a href="src/increase/types/lockbox_address_list_params.py">params</a>) -> <a href="./src/increase/types/lockbox_address.py">SyncPage[LockboxAddress]</a></code>

# LockboxRecipients

Types:

```python
from increase.types import LockboxRecipient
```

Methods:

- <code title="post /lockbox_recipients">client.lockbox_recipients.<a href="./src/increase/resources/lockbox_recipients.py">create</a>(\*\*<a href="src/increase/types/lockbox_recipient_create_params.py">params</a>) -> <a href="./src/increase/types/lockbox_recipient.py">LockboxRecipient</a></code>
- <code title="get /lockbox_recipients/{lockbox_recipient_id}">client.lockbox_recipients.<a href="./src/increase/resources/lockbox_recipients.py">retrieve</a>(lockbox_recipient_id) -> <a href="./src/increase/types/lockbox_recipient.py">LockboxRecipient</a></code>
- <code title="patch /lockbox_recipients/{lockbox_recipient_id}">client.lockbox_recipients.<a href="./src/increase/resources/lockbox_recipients.py">update</a>(lockbox_recipient_id, \*\*<a href="src/increase/types/lockbox_recipient_update_params.py">params</a>) -> <a href="./src/increase/types/lockbox_recipient.py">LockboxRecipient</a></code>
- <code title="get /lockbox_recipients">client.lockbox_recipients.<a href="./src/increase/resources/lockbox_recipients.py">list</a>(\*\*<a href="src/increase/types/lockbox_recipient_list_params.py">params</a>) -> <a href="./src/increase/types/lockbox_recipient.py">SyncPage[LockboxRecipient]</a></code>

# InboundMailItems

Types:

```python
from increase.types import InboundMailItem
```

Methods:

- <code title="get /inbound_mail_items/{inbound_mail_item_id}">client.inbound_mail_items.<a href="./src/increase/resources/inbound_mail_items.py">retrieve</a>(inbound_mail_item_id) -> <a href="./src/increase/types/inbound_mail_item.py">InboundMailItem</a></code>
- <code title="get /inbound_mail_items">client.inbound_mail_items.<a href="./src/increase/resources/inbound_mail_items.py">list</a>(\*\*<a href="src/increase/types/inbound_mail_item_list_params.py">params</a>) -> <a href="./src/increase/types/inbound_mail_item.py">SyncPage[InboundMailItem]</a></code>
- <code title="post /inbound_mail_items/{inbound_mail_item_id}/action">client.inbound_mail_items.<a href="./src/increase/resources/inbound_mail_items.py">action</a>(inbound_mail_item_id, \*\*<a href="src/increase/types/inbound_mail_item_action_params.py">params</a>) -> <a href="./src/increase/types/inbound_mail_item.py">InboundMailItem</a></code>

# RoutingNumbers

Types:

```python
from increase.types import RoutingNumberListResponse
```

Methods:

- <code title="get /routing_numbers">client.routing_numbers.<a href="./src/increase/resources/routing_numbers.py">list</a>(\*\*<a href="src/increase/types/routing_number_list_params.py">params</a>) -> <a href="./src/increase/types/routing_number_list_response.py">SyncPage[RoutingNumberListResponse]</a></code>

# ExternalAccounts

Types:

```python
from increase.types import ExternalAccount
```

Methods:

- <code title="post /external_accounts">client.external_accounts.<a href="./src/increase/resources/external_accounts.py">create</a>(\*\*<a href="src/increase/types/external_account_create_params.py">params</a>) -> <a href="./src/increase/types/external_account.py">ExternalAccount</a></code>
- <code title="get /external_accounts/{external_account_id}">client.external_accounts.<a href="./src/increase/resources/external_accounts.py">retrieve</a>(external_account_id) -> <a href="./src/increase/types/external_account.py">ExternalAccount</a></code>
- <code title="patch /external_accounts/{external_account_id}">client.external_accounts.<a href="./src/increase/resources/external_accounts.py">update</a>(external_account_id, \*\*<a href="src/increase/types/external_account_update_params.py">params</a>) -> <a href="./src/increase/types/external_account.py">ExternalAccount</a></code>
- <code title="get /external_accounts">client.external_accounts.<a href="./src/increase/resources/external_accounts.py">list</a>(\*\*<a href="src/increase/types/external_account_list_params.py">params</a>) -> <a href="./src/increase/types/external_account.py">SyncPage[ExternalAccount]</a></code>

# Entities

Types:

```python
from increase.types import Entity
```

Methods:

- <code title="post /entities">client.entities.<a href="./src/increase/resources/entities.py">create</a>(\*\*<a href="src/increase/types/entity_create_params.py">params</a>) -> <a href="./src/increase/types/entity.py">Entity</a></code>
- <code title="get /entities/{entity_id}">client.entities.<a href="./src/increase/resources/entities.py">retrieve</a>(entity_id) -> <a href="./src/increase/types/entity.py">Entity</a></code>
- <code title="patch /entities/{entity_id}">client.entities.<a href="./src/increase/resources/entities.py">update</a>(entity_id, \*\*<a href="src/increase/types/entity_update_params.py">params</a>) -> <a href="./src/increase/types/entity.py">Entity</a></code>
- <code title="get /entities">client.entities.<a href="./src/increase/resources/entities.py">list</a>(\*\*<a href="src/increase/types/entity_list_params.py">params</a>) -> <a href="./src/increase/types/entity.py">SyncPage[Entity]</a></code>
- <code title="post /entities/{entity_id}/archive">client.entities.<a href="./src/increase/resources/entities.py">archive</a>(entity_id) -> <a href="./src/increase/types/entity.py">Entity</a></code>

# BeneficialOwners

Types:

```python
from increase.types import EntityBeneficialOwner
```

Methods:

- <code title="post /entity_beneficial_owners">client.beneficial_owners.<a href="./src/increase/resources/beneficial_owners.py">create</a>(\*\*<a href="src/increase/types/beneficial_owner_create_params.py">params</a>) -> <a href="./src/increase/types/entity_beneficial_owner.py">EntityBeneficialOwner</a></code>
- <code title="get /entity_beneficial_owners/{entity_beneficial_owner_id}">client.beneficial_owners.<a href="./src/increase/resources/beneficial_owners.py">retrieve</a>(entity_beneficial_owner_id) -> <a href="./src/increase/types/entity_beneficial_owner.py">EntityBeneficialOwner</a></code>
- <code title="patch /entity_beneficial_owners/{entity_beneficial_owner_id}">client.beneficial_owners.<a href="./src/increase/resources/beneficial_owners.py">update</a>(entity_beneficial_owner_id, \*\*<a href="src/increase/types/beneficial_owner_update_params.py">params</a>) -> <a href="./src/increase/types/entity_beneficial_owner.py">EntityBeneficialOwner</a></code>
- <code title="get /entity_beneficial_owners">client.beneficial_owners.<a href="./src/increase/resources/beneficial_owners.py">list</a>(\*\*<a href="src/increase/types/beneficial_owner_list_params.py">params</a>) -> <a href="./src/increase/types/entity_beneficial_owner.py">SyncPage[EntityBeneficialOwner]</a></code>
- <code title="post /entity_beneficial_owners/{entity_beneficial_owner_id}/archive">client.beneficial_owners.<a href="./src/increase/resources/beneficial_owners.py">archive</a>(entity_beneficial_owner_id) -> <a href="./src/increase/types/entity_beneficial_owner.py">EntityBeneficialOwner</a></code>

# SupplementalDocuments

Types:

```python
from increase.types import EntitySupplementalDocument
```

Methods:

- <code title="post /entity_supplemental_documents">client.supplemental_documents.<a href="./src/increase/resources/supplemental_documents.py">create</a>(\*\*<a href="src/increase/types/supplemental_document_create_params.py">params</a>) -> <a href="./src/increase/types/entity_supplemental_document.py">EntitySupplementalDocument</a></code>
- <code title="get /entity_supplemental_documents">client.supplemental_documents.<a href="./src/increase/resources/supplemental_documents.py">list</a>(\*\*<a href="src/increase/types/supplemental_document_list_params.py">params</a>) -> <a href="./src/increase/types/entity_supplemental_document.py">SyncPage[EntitySupplementalDocument]</a></code>

# EntityOnboardingSessions

Types:

```python
from increase.types import EntityOnboardingSession
```

Methods:

- <code title="post /entity_onboarding_sessions">client.entity_onboarding_sessions.<a href="./src/increase/resources/entity_onboarding_sessions.py">create</a>(\*\*<a href="src/increase/types/entity_onboarding_session_create_params.py">params</a>) -> <a href="./src/increase/types/entity_onboarding_session.py">EntityOnboardingSession</a></code>
- <code title="get /entity_onboarding_sessions/{entity_onboarding_session_id}">client.entity_onboarding_sessions.<a href="./src/increase/resources/entity_onboarding_sessions.py">retrieve</a>(entity_onboarding_session_id) -> <a href="./src/increase/types/entity_onboarding_session.py">EntityOnboardingSession</a></code>
- <code title="get /entity_onboarding_sessions">client.entity_onboarding_sessions.<a href="./src/increase/resources/entity_onboarding_sessions.py">list</a>(\*\*<a href="src/increase/types/entity_onboarding_session_list_params.py">params</a>) -> <a href="./src/increase/types/entity_onboarding_session.py">SyncPage[EntityOnboardingSession]</a></code>
- <code title="post /entity_onboarding_sessions/{entity_onboarding_session_id}/expire">client.entity_onboarding_sessions.<a href="./src/increase/resources/entity_onboarding_sessions.py">expire</a>(entity_onboarding_session_id) -> <a href="./src/increase/types/entity_onboarding_session.py">EntityOnboardingSession</a></code>

# Programs

Types:

```python
from increase.types import Program
```

Methods:

- <code title="get /programs/{program_id}">client.programs.<a href="./src/increase/resources/programs.py">retrieve</a>(program_id) -> <a href="./src/increase/types/program.py">Program</a></code>
- <code title="get /programs">client.programs.<a href="./src/increase/resources/programs.py">list</a>(\*\*<a href="src/increase/types/program_list_params.py">params</a>) -> <a href="./src/increase/types/program.py">SyncPage[Program]</a></code>

# AccountStatements

Types:

```python
from increase.types import AccountStatement
```

Methods:

- <code title="get /account_statements/{account_statement_id}">client.account_statements.<a href="./src/increase/resources/account_statements.py">retrieve</a>(account_statement_id) -> <a href="./src/increase/types/account_statement.py">AccountStatement</a></code>
- <code title="get /account_statements">client.account_statements.<a href="./src/increase/resources/account_statements.py">list</a>(\*\*<a href="src/increase/types/account_statement_list_params.py">params</a>) -> <a href="./src/increase/types/account_statement.py">SyncPage[AccountStatement]</a></code>

# Files

Types:

```python
from increase.types import File
```

Methods:

- <code title="post /files">client.files.<a href="./src/increase/resources/files.py">create</a>(\*\*<a href="src/increase/types/file_create_params.py">params</a>) -> <a href="./src/increase/types/file.py">File</a></code>
- <code title="get /files/{file_id}">client.files.<a href="./src/increase/resources/files.py">retrieve</a>(file_id) -> <a href="./src/increase/types/file.py">File</a></code>
- <code title="get /files">client.files.<a href="./src/increase/resources/files.py">list</a>(\*\*<a href="src/increase/types/file_list_params.py">params</a>) -> <a href="./src/increase/types/file.py">SyncPage[File]</a></code>
- <code title="get /files/{file_id}/contents">client.files.<a href="./src/increase/resources/files.py">contents</a>(file_id) -> BinaryAPIResponse</code>

# FileLinks

Types:

```python
from increase.types import FileLink
```

Methods:

- <code title="post /file_links">client.file_links.<a href="./src/increase/resources/file_links.py">create</a>(\*\*<a href="src/increase/types/file_link_create_params.py">params</a>) -> <a href="./src/increase/types/file_link.py">FileLink</a></code>

# Exports

Types:

```python
from increase.types import Export
```

Methods:

- <code title="post /exports">client.exports.<a href="./src/increase/resources/exports.py">create</a>(\*\*<a href="src/increase/types/export_create_params.py">params</a>) -> <a href="./src/increase/types/export.py">Export</a></code>
- <code title="get /exports/{export_id}">client.exports.<a href="./src/increase/resources/exports.py">retrieve</a>(export_id) -> <a href="./src/increase/types/export.py">Export</a></code>
- <code title="get /exports">client.exports.<a href="./src/increase/resources/exports.py">list</a>(\*\*<a href="src/increase/types/export_list_params.py">params</a>) -> <a href="./src/increase/types/export.py">SyncPage[Export]</a></code>

# Events

Types:

```python
from increase.types import Event, UnwrapWebhookEvent
```

Methods:

- <code title="get /events/{event_id}">client.events.<a href="./src/increase/resources/events.py">retrieve</a>(event_id) -> <a href="./src/increase/types/event.py">Event</a></code>
- <code title="get /events">client.events.<a href="./src/increase/resources/events.py">list</a>(\*\*<a href="src/increase/types/event_list_params.py">params</a>) -> <a href="./src/increase/types/event.py">SyncPage[Event]</a></code>

# EventSubscriptions

Types:

```python
from increase.types import EventSubscription
```

Methods:

- <code title="post /event_subscriptions">client.event_subscriptions.<a href="./src/increase/resources/event_subscriptions.py">create</a>(\*\*<a href="src/increase/types/event_subscription_create_params.py">params</a>) -> <a href="./src/increase/types/event_subscription.py">EventSubscription</a></code>
- <code title="get /event_subscriptions/{event_subscription_id}">client.event_subscriptions.<a href="./src/increase/resources/event_subscriptions.py">retrieve</a>(event_subscription_id) -> <a href="./src/increase/types/event_subscription.py">EventSubscription</a></code>
- <code title="patch /event_subscriptions/{event_subscription_id}">client.event_subscriptions.<a href="./src/increase/resources/event_subscriptions.py">update</a>(event_subscription_id, \*\*<a href="src/increase/types/event_subscription_update_params.py">params</a>) -> <a href="./src/increase/types/event_subscription.py">EventSubscription</a></code>
- <code title="get /event_subscriptions">client.event_subscriptions.<a href="./src/increase/resources/event_subscriptions.py">list</a>(\*\*<a href="src/increase/types/event_subscription_list_params.py">params</a>) -> <a href="./src/increase/types/event_subscription.py">SyncPage[EventSubscription]</a></code>

# RealTimeDecisions

Types:

```python
from increase.types import RealTimeDecision
```

Methods:

- <code title="get /real_time_decisions/{real_time_decision_id}">client.real_time_decisions.<a href="./src/increase/resources/real_time_decisions.py">retrieve</a>(real_time_decision_id) -> <a href="./src/increase/types/real_time_decision.py">RealTimeDecision</a></code>
- <code title="post /real_time_decisions/{real_time_decision_id}/action">client.real_time_decisions.<a href="./src/increase/resources/real_time_decisions.py">action</a>(real_time_decision_id, \*\*<a href="src/increase/types/real_time_decision_action_params.py">params</a>) -> <a href="./src/increase/types/real_time_decision.py">RealTimeDecision</a></code>

# SecurityAuditLogs

Types:

```python
from increase.types import SecurityAuditLog
```

Methods:

- <code title="get /security_audit_logs/{security_audit_log_id}">client.security_audit_logs.<a href="./src/increase/resources/security_audit_logs.py">retrieve</a>(security_audit_log_id) -> <a href="./src/increase/types/security_audit_log.py">SecurityAuditLog</a></code>
- <code title="get /security_audit_logs">client.security_audit_logs.<a href="./src/increase/resources/security_audit_logs.py">list</a>(\*\*<a href="src/increase/types/security_audit_log_list_params.py">params</a>) -> <a href="./src/increase/types/security_audit_log.py">SyncPage[SecurityAuditLog]</a></code>

# IntrafiAccountEnrollments

Types:

```python
from increase.types import IntrafiAccountEnrollment
```

Methods:

- <code title="post /intrafi_account_enrollments">client.intrafi_account_enrollments.<a href="./src/increase/resources/intrafi_account_enrollments.py">create</a>(\*\*<a href="src/increase/types/intrafi_account_enrollment_create_params.py">params</a>) -> <a href="./src/increase/types/intrafi_account_enrollment.py">IntrafiAccountEnrollment</a></code>
- <code title="get /intrafi_account_enrollments/{intrafi_account_enrollment_id}">client.intrafi_account_enrollments.<a href="./src/increase/resources/intrafi_account_enrollments.py">retrieve</a>(intrafi_account_enrollment_id) -> <a href="./src/increase/types/intrafi_account_enrollment.py">IntrafiAccountEnrollment</a></code>
- <code title="get /intrafi_account_enrollments">client.intrafi_account_enrollments.<a href="./src/increase/resources/intrafi_account_enrollments.py">list</a>(\*\*<a href="src/increase/types/intrafi_account_enrollment_list_params.py">params</a>) -> <a href="./src/increase/types/intrafi_account_enrollment.py">SyncPage[IntrafiAccountEnrollment]</a></code>
- <code title="post /intrafi_account_enrollments/{intrafi_account_enrollment_id}/unenroll">client.intrafi_account_enrollments.<a href="./src/increase/resources/intrafi_account_enrollments.py">unenroll</a>(intrafi_account_enrollment_id) -> <a href="./src/increase/types/intrafi_account_enrollment.py">IntrafiAccountEnrollment</a></code>

# IntrafiBalances

Types:

```python
from increase.types import IntrafiBalance
```

Methods:

- <code title="get /accounts/{account_id}/intrafi_balance">client.intrafi_balances.<a href="./src/increase/resources/intrafi_balances.py">intrafi_balance</a>(account_id) -> <a href="./src/increase/types/intrafi_balance.py">IntrafiBalance</a></code>

# IntrafiExclusions

Types:

```python
from increase.types import IntrafiExclusion
```

Methods:

- <code title="post /intrafi_exclusions">client.intrafi_exclusions.<a href="./src/increase/resources/intrafi_exclusions.py">create</a>(\*\*<a href="src/increase/types/intrafi_exclusion_create_params.py">params</a>) -> <a href="./src/increase/types/intrafi_exclusion.py">IntrafiExclusion</a></code>
- <code title="get /intrafi_exclusions/{intrafi_exclusion_id}">client.intrafi_exclusions.<a href="./src/increase/resources/intrafi_exclusions.py">retrieve</a>(intrafi_exclusion_id) -> <a href="./src/increase/types/intrafi_exclusion.py">IntrafiExclusion</a></code>
- <code title="get /intrafi_exclusions">client.intrafi_exclusions.<a href="./src/increase/resources/intrafi_exclusions.py">list</a>(\*\*<a href="src/increase/types/intrafi_exclusion_list_params.py">params</a>) -> <a href="./src/increase/types/intrafi_exclusion.py">SyncPage[IntrafiExclusion]</a></code>
- <code title="post /intrafi_exclusions/{intrafi_exclusion_id}/archive">client.intrafi_exclusions.<a href="./src/increase/resources/intrafi_exclusions.py">archive</a>(intrafi_exclusion_id) -> <a href="./src/increase/types/intrafi_exclusion.py">IntrafiExclusion</a></code>

# CardTokens

Types:

```python
from increase.types import CardToken, CardTokenCapabilities
```

Methods:

- <code title="get /card_tokens/{card_token_id}">client.card_tokens.<a href="./src/increase/resources/card_tokens.py">retrieve</a>(card_token_id) -> <a href="./src/increase/types/card_token.py">CardToken</a></code>
- <code title="get /card_tokens">client.card_tokens.<a href="./src/increase/resources/card_tokens.py">list</a>(\*\*<a href="src/increase/types/card_token_list_params.py">params</a>) -> <a href="./src/increase/types/card_token.py">SyncPage[CardToken]</a></code>
- <code title="get /card_tokens/{card_token_id}/capabilities">client.card_tokens.<a href="./src/increase/resources/card_tokens.py">capabilities</a>(card_token_id) -> <a href="./src/increase/types/card_token_capabilities.py">CardTokenCapabilities</a></code>

# CardPushTransfers

Types:

```python
from increase.types import CardPushTransfer
```

Methods:

- <code title="post /card_push_transfers">client.card_push_transfers.<a href="./src/increase/resources/card_push_transfers.py">create</a>(\*\*<a href="src/increase/types/card_push_transfer_create_params.py">params</a>) -> <a href="./src/increase/types/card_push_transfer.py">CardPushTransfer</a></code>
- <code title="get /card_push_transfers/{card_push_transfer_id}">client.card_push_transfers.<a href="./src/increase/resources/card_push_transfers.py">retrieve</a>(card_push_transfer_id) -> <a href="./src/increase/types/card_push_transfer.py">CardPushTransfer</a></code>
- <code title="get /card_push_transfers">client.card_push_transfers.<a href="./src/increase/resources/card_push_transfers.py">list</a>(\*\*<a href="src/increase/types/card_push_transfer_list_params.py">params</a>) -> <a href="./src/increase/types/card_push_transfer.py">SyncPage[CardPushTransfer]</a></code>
- <code title="post /card_push_transfers/{card_push_transfer_id}/approve">client.card_push_transfers.<a href="./src/increase/resources/card_push_transfers.py">approve</a>(card_push_transfer_id) -> <a href="./src/increase/types/card_push_transfer.py">CardPushTransfer</a></code>
- <code title="post /card_push_transfers/{card_push_transfer_id}/cancel">client.card_push_transfers.<a href="./src/increase/resources/card_push_transfers.py">cancel</a>(card_push_transfer_id) -> <a href="./src/increase/types/card_push_transfer.py">CardPushTransfer</a></code>

# CardValidations

Types:

```python
from increase.types import CardValidation
```

Methods:

- <code title="post /card_validations">client.card_validations.<a href="./src/increase/resources/card_validations.py">create</a>(\*\*<a href="src/increase/types/card_validation_create_params.py">params</a>) -> <a href="./src/increase/types/card_validation.py">CardValidation</a></code>
- <code title="get /card_validations/{card_validation_id}">client.card_validations.<a href="./src/increase/resources/card_validations.py">retrieve</a>(card_validation_id) -> <a href="./src/increase/types/card_validation.py">CardValidation</a></code>
- <code title="get /card_validations">client.card_validations.<a href="./src/increase/resources/card_validations.py">list</a>(\*\*<a href="src/increase/types/card_validation_list_params.py">params</a>) -> <a href="./src/increase/types/card_validation.py">SyncPage[CardValidation]</a></code>

# PhysicalCheckBatches

Types:

```python
from increase.types import PhysicalCheckBatch
```

Methods:

- <code title="post /physical_check_batches">client.physical_check_batches.<a href="./src/increase/resources/physical_check_batches.py">create</a>(\*\*<a href="src/increase/types/physical_check_batch_create_params.py">params</a>) -> <a href="./src/increase/types/physical_check_batch.py">PhysicalCheckBatch</a></code>
- <code title="post /physical_check_batches/{physical_check_batch_id}/cancel">client.physical_check_batches.<a href="./src/increase/resources/physical_check_batches.py">cancel</a>(physical_check_batch_id) -> <a href="./src/increase/types/physical_check_batch.py">PhysicalCheckBatch</a></code>
- <code title="post /physical_check_batches/{physical_check_batch_id}/complete">client.physical_check_batches.<a href="./src/increase/resources/physical_check_batches.py">complete</a>(physical_check_batch_id) -> <a href="./src/increase/types/physical_check_batch.py">PhysicalCheckBatch</a></code>

# Simulations

## InterestPayments

Methods:

- <code title="post /simulations/interest_payments">client.simulations.interest_payments.<a href="./src/increase/resources/simulations/interest_payments.py">create</a>(\*\*<a href="src/increase/types/simulations/interest_payment_create_params.py">params</a>) -> <a href="./src/increase/types/transaction.py">Transaction</a></code>

## AccountRevenuePayments

Methods:

- <code title="post /simulations/account_revenue_payments">client.simulations.account_revenue_payments.<a href="./src/increase/resources/simulations/account_revenue_payments.py">create</a>(\*\*<a href="src/increase/types/simulations/account_revenue_payment_create_params.py">params</a>) -> <a href="./src/increase/types/transaction.py">Transaction</a></code>

## CardAuthorizations

Types:

```python
from increase.types.simulations import CardAuthorizationCreateResponse
```

Methods:

- <code title="post /simulations/card_authorizations">client.simulations.card_authorizations.<a href="./src/increase/resources/simulations/card_authorizations.py">create</a>(\*\*<a href="src/increase/types/simulations/card_authorization_create_params.py">params</a>) -> <a href="./src/increase/types/simulations/card_authorization_create_response.py">CardAuthorizationCreateResponse</a></code>

## CardBalanceInquiries

Methods:

- <code title="post /simulations/card_balance_inquiries">client.simulations.card_balance_inquiries.<a href="./src/increase/resources/simulations/card_balance_inquiries.py">create</a>(\*\*<a href="src/increase/types/simulations/card_balance_inquiry_create_params.py">params</a>) -> <a href="./src/increase/types/card_payment.py">CardPayment</a></code>

## CardValidations

Methods:

- <code title="post /simulations/card_validations">client.simulations.card_validations.<a href="./src/increase/resources/simulations/card_validations.py">create</a>(\*\*<a href="src/increase/types/simulations/card_validation_create_params.py">params</a>) -> <a href="./src/increase/types/card_payment.py">CardPayment</a></code>

## CardFinancials

Methods:

- <code title="post /simulations/card_financials">client.simulations.card_financials.<a href="./src/increase/resources/simulations/card_financials.py">create</a>(\*\*<a href="src/increase/types/simulations/card_financial_create_params.py">params</a>) -> <a href="./src/increase/types/card_payment.py">CardPayment</a></code>

## CardAuthorizationExpirations

Methods:

- <code title="post /simulations/card_authorization_expirations">client.simulations.card_authorization_expirations.<a href="./src/increase/resources/simulations/card_authorization_expirations.py">create</a>(\*\*<a href="src/increase/types/simulations/card_authorization_expiration_create_params.py">params</a>) -> <a href="./src/increase/types/card_payment.py">CardPayment</a></code>

## CardSettlements

Methods:

- <code title="post /simulations/card_settlements">client.simulations.card_settlements.<a href="./src/increase/resources/simulations/card_settlements.py">create</a>(\*\*<a href="src/increase/types/simulations/card_settlement_create_params.py">params</a>) -> <a href="./src/increase/types/transaction.py">Transaction</a></code>

## CardReversals

Methods:

- <code title="post /simulations/card_reversals">client.simulations.card_reversals.<a href="./src/increase/resources/simulations/card_reversals.py">create</a>(\*\*<a href="src/increase/types/simulations/card_reversal_create_params.py">params</a>) -> <a href="./src/increase/types/card_payment.py">CardPayment</a></code>

## CardIncrements

Methods:

- <code title="post /simulations/card_increments">client.simulations.card_increments.<a href="./src/increase/resources/simulations/card_increments.py">create</a>(\*\*<a href="src/increase/types/simulations/card_increment_create_params.py">params</a>) -> <a href="./src/increase/types/card_payment.py">CardPayment</a></code>

## CardFuelConfirmations

Methods:

- <code title="post /simulations/card_fuel_confirmations">client.simulations.card_fuel_confirmations.<a href="./src/increase/resources/simulations/card_fuel_confirmations.py">create</a>(\*\*<a href="src/increase/types/simulations/card_fuel_confirmation_create_params.py">params</a>) -> <a href="./src/increase/types/card_payment.py">CardPayment</a></code>

## CardRefunds

Methods:

- <code title="post /simulations/card_refunds">client.simulations.card_refunds.<a href="./src/increase/resources/simulations/card_refunds.py">create</a>(\*\*<a href="src/increase/types/simulations/card_refund_create_params.py">params</a>) -> <a href="./src/increase/types/transaction.py">Transaction</a></code>

## CardAuthentications

Methods:

- <code title="post /simulations/card_authentications">client.simulations.card_authentications.<a href="./src/increase/resources/simulations/card_authentications.py">create</a>(\*\*<a href="src/increase/types/simulations/card_authentication_create_params.py">params</a>) -> <a href="./src/increase/types/card_payment.py">CardPayment</a></code>
- <code title="post /simulations/card_authentications/{card_payment_id}/challenge_attempts">client.simulations.card_authentications.<a href="./src/increase/resources/simulations/card_authentications.py">challenge_attempts</a>(card_payment_id, \*\*<a href="src/increase/types/simulations/card_authentication_challenge_attempts_params.py">params</a>) -> <a href="./src/increase/types/card_payment.py">CardPayment</a></code>
- <code title="post /simulations/card_authentications/{card_payment_id}/challenges">client.simulations.card_authentications.<a href="./src/increase/resources/simulations/card_authentications.py">challenges</a>(card_payment_id) -> <a href="./src/increase/types/card_payment.py">CardPayment</a></code>

## CardPurchaseSupplements

Methods:

- <code title="post /simulations/card_purchase_supplements">client.simulations.card_purchase_supplements.<a href="./src/increase/resources/simulations/card_purchase_supplements.py">create</a>(\*\*<a href="src/increase/types/simulations/card_purchase_supplement_create_params.py">params</a>) -> <a href="./src/increase/types/card_purchase_supplement.py">CardPurchaseSupplement</a></code>

## CardDisputes

Methods:

- <code title="post /simulations/card_disputes/{card_dispute_id}/action">client.simulations.card_disputes.<a href="./src/increase/resources/simulations/card_disputes.py">action</a>(card_dispute_id, \*\*<a href="src/increase/types/simulations/card_dispute_action_params.py">params</a>) -> <a href="./src/increase/types/card_dispute.py">CardDispute</a></code>

## PhysicalCards

Methods:

- <code title="post /simulations/physical_cards/{physical_card_id}/tracking_updates">client.simulations.physical_cards.<a href="./src/increase/resources/simulations/physical_cards.py">create</a>(physical_card_id, \*\*<a href="src/increase/types/simulations/physical_card_create_params.py">params</a>) -> <a href="./src/increase/types/physical_card.py">PhysicalCard</a></code>
- <code title="post /simulations/physical_cards/{physical_card_id}/advance_shipment">client.simulations.physical_cards.<a href="./src/increase/resources/simulations/physical_cards.py">advance_shipment</a>(physical_card_id, \*\*<a href="src/increase/types/simulations/physical_card_advance_shipment_params.py">params</a>) -> <a href="./src/increase/types/physical_card.py">PhysicalCard</a></code>

## DigitalWalletTokenRequests

Types:

```python
from increase.types.simulations import DigitalWalletTokenRequestCreateResponse
```

Methods:

- <code title="post /simulations/digital_wallet_token_requests">client.simulations.digital_wallet_token_requests.<a href="./src/increase/resources/simulations/digital_wallet_token_requests.py">create</a>(\*\*<a href="src/increase/types/simulations/digital_wallet_token_request_create_params.py">params</a>) -> <a href="./src/increase/types/simulations/digital_wallet_token_request_create_response.py">DigitalWalletTokenRequestCreateResponse</a></code>

## PendingTransactions

Methods:

- <code title="post /simulations/pending_transactions/{pending_transaction_id}/release_inbound_funds_hold">client.simulations.pending_transactions.<a href="./src/increase/resources/simulations/pending_transactions.py">release_inbound_funds_hold</a>(pending_transaction_id) -> <a href="./src/increase/types/pending_transaction.py">PendingTransaction</a></code>

## ACHTransfers

Methods:

- <code title="post /simulations/ach_transfers/{ach_transfer_id}/acknowledge">client.simulations.ach_transfers.<a href="./src/increase/resources/simulations/ach_transfers.py">acknowledge</a>(ach_transfer_id) -> <a href="./src/increase/types/ach_transfer.py">ACHTransfer</a></code>
- <code title="post /simulations/ach_transfers/{ach_transfer_id}/create_notification_of_change">client.simulations.ach_transfers.<a href="./src/increase/resources/simulations/ach_transfers.py">create_notification_of_change</a>(ach_transfer_id, \*\*<a href="src/increase/types/simulations/ach_transfer_create_notification_of_change_params.py">params</a>) -> <a href="./src/increase/types/ach_transfer.py">ACHTransfer</a></code>
- <code title="post /simulations/ach_transfers/{ach_transfer_id}/return">client.simulations.ach*transfers.<a href="./src/increase/resources/simulations/ach_transfers.py">return*</a>(ach_transfer_id, \*\*<a href="src/increase/types/simulations/ach_transfer_return_params.py">params</a>) -> <a href="./src/increase/types/ach_transfer.py">ACHTransfer</a></code>
- <code title="post /simulations/ach_transfers/{ach_transfer_id}/settle">client.simulations.ach_transfers.<a href="./src/increase/resources/simulations/ach_transfers.py">settle</a>(ach_transfer_id, \*\*<a href="src/increase/types/simulations/ach_transfer_settle_params.py">params</a>) -> <a href="./src/increase/types/ach_transfer.py">ACHTransfer</a></code>
- <code title="post /simulations/ach_transfers/{ach_transfer_id}/submit">client.simulations.ach_transfers.<a href="./src/increase/resources/simulations/ach_transfers.py">submit</a>(ach_transfer_id) -> <a href="./src/increase/types/ach_transfer.py">ACHTransfer</a></code>

## InboundACHTransfers

Methods:

- <code title="post /simulations/inbound_ach_transfers">client.simulations.inbound_ach_transfers.<a href="./src/increase/resources/simulations/inbound_ach_transfers.py">create</a>(\*\*<a href="src/increase/types/simulations/inbound_ach_transfer_create_params.py">params</a>) -> <a href="./src/increase/types/inbound_ach_transfer.py">InboundACHTransfer</a></code>

## WireTransfers

Methods:

- <code title="post /simulations/wire_transfers/{wire_transfer_id}/reverse">client.simulations.wire_transfers.<a href="./src/increase/resources/simulations/wire_transfers.py">reverse</a>(wire_transfer_id) -> <a href="./src/increase/types/wire_transfer.py">WireTransfer</a></code>
- <code title="post /simulations/wire_transfers/{wire_transfer_id}/submit">client.simulations.wire_transfers.<a href="./src/increase/resources/simulations/wire_transfers.py">submit</a>(wire_transfer_id) -> <a href="./src/increase/types/wire_transfer.py">WireTransfer</a></code>

## InboundWireTransfers

Methods:

- <code title="post /simulations/inbound_wire_transfers">client.simulations.inbound_wire_transfers.<a href="./src/increase/resources/simulations/inbound_wire_transfers.py">create</a>(\*\*<a href="src/increase/types/simulations/inbound_wire_transfer_create_params.py">params</a>) -> <a href="./src/increase/types/inbound_wire_transfer.py">InboundWireTransfer</a></code>

## WireDrawdownRequests

Methods:

- <code title="post /simulations/wire_drawdown_requests/{wire_drawdown_request_id}/refuse">client.simulations.wire_drawdown_requests.<a href="./src/increase/resources/simulations/wire_drawdown_requests.py">refuse</a>(wire_drawdown_request_id, \*\*<a href="src/increase/types/simulations/wire_drawdown_request_refuse_params.py">params</a>) -> <a href="./src/increase/types/wire_drawdown_request.py">WireDrawdownRequest</a></code>
- <code title="post /simulations/wire_drawdown_requests/{wire_drawdown_request_id}/submit">client.simulations.wire_drawdown_requests.<a href="./src/increase/resources/simulations/wire_drawdown_requests.py">submit</a>(wire_drawdown_request_id) -> <a href="./src/increase/types/wire_drawdown_request.py">WireDrawdownRequest</a></code>

## InboundWireDrawdownRequests

Methods:

- <code title="post /simulations/inbound_wire_drawdown_requests">client.simulations.inbound_wire_drawdown_requests.<a href="./src/increase/resources/simulations/inbound_wire_drawdown_requests.py">create</a>(\*\*<a href="src/increase/types/simulations/inbound_wire_drawdown_request_create_params.py">params</a>) -> <a href="./src/increase/types/inbound_wire_drawdown_request.py">InboundWireDrawdownRequest</a></code>

## CheckTransfers

Methods:

- <code title="post /simulations/check_transfers/{check_transfer_id}/mail">client.simulations.check_transfers.<a href="./src/increase/resources/simulations/check_transfers.py">mail</a>(check_transfer_id) -> <a href="./src/increase/types/check_transfer.py">CheckTransfer</a></code>

## Checkbooks

Methods:

- <code title="post /simulations/checkbooks/{checkbook_id}/mail">client.simulations.checkbooks.<a href="./src/increase/resources/simulations/checkbooks.py">mail</a>(checkbook_id) -> <a href="./src/increase/types/checkbook.py">Checkbook</a></code>

## InboundCheckDeposits

Methods:

- <code title="post /simulations/inbound_check_deposits">client.simulations.inbound_check_deposits.<a href="./src/increase/resources/simulations/inbound_check_deposits.py">create</a>(\*\*<a href="src/increase/types/simulations/inbound_check_deposit_create_params.py">params</a>) -> <a href="./src/increase/types/inbound_check_deposit.py">InboundCheckDeposit</a></code>
- <code title="post /simulations/inbound_check_deposits/{inbound_check_deposit_id}/accept">client.simulations.inbound_check_deposits.<a href="./src/increase/resources/simulations/inbound_check_deposits.py">accept</a>(inbound_check_deposit_id) -> <a href="./src/increase/types/inbound_check_deposit.py">InboundCheckDeposit</a></code>
- <code title="post /simulations/inbound_check_deposits/{inbound_check_deposit_id}/adjustment">client.simulations.inbound_check_deposits.<a href="./src/increase/resources/simulations/inbound_check_deposits.py">adjustment</a>(inbound_check_deposit_id, \*\*<a href="src/increase/types/simulations/inbound_check_deposit_adjustment_params.py">params</a>) -> <a href="./src/increase/types/inbound_check_deposit.py">InboundCheckDeposit</a></code>

## RealTimePaymentsTransfers

Methods:

- <code title="post /simulations/real_time_payments_transfers/{real_time_payments_transfer_id}/complete">client.simulations.real_time_payments_transfers.<a href="./src/increase/resources/simulations/real_time_payments_transfers.py">complete</a>(real_time_payments_transfer_id, \*\*<a href="src/increase/types/simulations/real_time_payments_transfer_complete_params.py">params</a>) -> <a href="./src/increase/types/real_time_payments_transfer.py">RealTimePaymentsTransfer</a></code>

## InboundRealTimePaymentsTransfers

Methods:

- <code title="post /simulations/inbound_real_time_payments_transfers">client.simulations.inbound_real_time_payments_transfers.<a href="./src/increase/resources/simulations/inbound_real_time_payments_transfers.py">create</a>(\*\*<a href="src/increase/types/simulations/inbound_real_time_payments_transfer_create_params.py">params</a>) -> <a href="./src/increase/types/inbound_real_time_payments_transfer.py">InboundRealTimePaymentsTransfer</a></code>

## FednowTransfers

Methods:

- <code title="post /simulations/fednow_transfers/{fednow_transfer_id}/complete">client.simulations.fednow_transfers.<a href="./src/increase/resources/simulations/fednow_transfers.py">complete</a>(fednow_transfer_id, \*\*<a href="src/increase/types/simulations/fednow_transfer_complete_params.py">params</a>) -> <a href="./src/increase/types/fednow_transfer.py">FednowTransfer</a></code>

## InboundFednowTransfers

Methods:

- <code title="post /simulations/inbound_fednow_transfers">client.simulations.inbound_fednow_transfers.<a href="./src/increase/resources/simulations/inbound_fednow_transfers.py">create</a>(\*\*<a href="src/increase/types/simulations/inbound_fednow_transfer_create_params.py">params</a>) -> <a href="./src/increase/types/inbound_fednow_transfer.py">InboundFednowTransfer</a></code>

## CheckDeposits

Methods:

- <code title="post /simulations/check_deposits/{check_deposit_id}/adjustment">client.simulations.check_deposits.<a href="./src/increase/resources/simulations/check_deposits.py">adjustment</a>(check_deposit_id, \*\*<a href="src/increase/types/simulations/check_deposit_adjustment_params.py">params</a>) -> <a href="./src/increase/types/check_deposit.py">CheckDeposit</a></code>
- <code title="post /simulations/check_deposits/{check_deposit_id}/reject">client.simulations.check_deposits.<a href="./src/increase/resources/simulations/check_deposits.py">reject</a>(check_deposit_id) -> <a href="./src/increase/types/check_deposit.py">CheckDeposit</a></code>
- <code title="post /simulations/check_deposits/{check_deposit_id}/return">client.simulations.check*deposits.<a href="./src/increase/resources/simulations/check_deposits.py">return*</a>(check_deposit_id) -> <a href="./src/increase/types/check_deposit.py">CheckDeposit</a></code>
- <code title="post /simulations/check_deposits/{check_deposit_id}/submit">client.simulations.check_deposits.<a href="./src/increase/resources/simulations/check_deposits.py">submit</a>(check_deposit_id, \*\*<a href="src/increase/types/simulations/check_deposit_submit_params.py">params</a>) -> <a href="./src/increase/types/check_deposit.py">CheckDeposit</a></code>

## InboundMailItems

Methods:

- <code title="post /simulations/inbound_mail_items">client.simulations.inbound_mail_items.<a href="./src/increase/resources/simulations/inbound_mail_items.py">create</a>(\*\*<a href="src/increase/types/simulations/inbound_mail_item_create_params.py">params</a>) -> <a href="./src/increase/types/inbound_mail_item.py">InboundMailItem</a></code>

## Entities

Methods:

- <code title="post /simulations/entities/{entity_id}/update_validation">client.simulations.entities.<a href="./src/increase/resources/simulations/entities.py">update_validation</a>(entity_id, \*\*<a href="src/increase/types/simulations/entity_update_validation_params.py">params</a>) -> <a href="./src/increase/types/entity.py">Entity</a></code>

## EntityOnboardingSessions

Methods:

- <code title="post /simulations/entity_onboarding_sessions/{entity_onboarding_session_id}/submit">client.simulations.entity_onboarding_sessions.<a href="./src/increase/resources/simulations/entity_onboarding_sessions.py">submit</a>(entity_onboarding_session_id) -> <a href="./src/increase/types/entity_onboarding_session.py">EntityOnboardingSession</a></code>

## Programs

Methods:

- <code title="post /simulations/programs">client.simulations.programs.<a href="./src/increase/resources/simulations/programs.py">create</a>(\*\*<a href="src/increase/types/simulations/program_create_params.py">params</a>) -> <a href="./src/increase/types/program.py">Program</a></code>

## AccountStatements

Methods:

- <code title="post /simulations/account_statements">client.simulations.account_statements.<a href="./src/increase/resources/simulations/account_statements.py">create</a>(\*\*<a href="src/increase/types/simulations/account_statement_create_params.py">params</a>) -> <a href="./src/increase/types/account_statement.py">AccountStatement</a></code>

## Exports

Methods:

- <code title="post /simulations/exports">client.simulations.exports.<a href="./src/increase/resources/simulations/exports.py">create</a>(\*\*<a href="src/increase/types/simulations/export_create_params.py">params</a>) -> <a href="./src/increase/types/export.py">Export</a></code>

## SecurityAuditLogs

Methods:

- <code title="post /simulations/security_audit_logs">client.simulations.security_audit_logs.<a href="./src/increase/resources/simulations/security_audit_logs.py">create</a>() -> <a href="./src/increase/types/security_audit_log.py">SecurityAuditLog</a></code>

## CardTokens

Methods:

- <code title="post /simulations/card_tokens">client.simulations.card_tokens.<a href="./src/increase/resources/simulations/card_tokens.py">create</a>(\*\*<a href="src/increase/types/simulations/card_token_create_params.py">params</a>) -> <a href="./src/increase/types/card_token.py">CardToken</a></code>
