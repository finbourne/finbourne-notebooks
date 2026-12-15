# Standard transaction types

This folder holds FINBOURNE's standard set of LUSID transaction types, with the sides and properties that they use. The notebooks in this repository load them into the scope `FINBOURNE_RECOMMENDED_TXN_TYPES`.

## What's in this folder

| Path | Contents |
|------|----------|
| `data/fbnconfig/FINBOURNE_RECOMMENDED_TXN_TYPES.json` | The properties, sides and transaction types, in fbnconfig format |
| `data/request-body/` | The same properties, sides and transaction types as LUSID API request bodies |

The request body files are:

| File | Contents |
|------|----------|
| `properties.json` | The property definitions that the types use |
| `sides.json` | The side definitions |
| `transaction_types.json` | The trading types |
| `transaction_types_corporate_action.json` | The corporate action types |
| `transaction_types_instrument_events.json` | The instrument event types |
| `transaction_types_fund_fees.json` | The fund fee types |

To use the types in a portfolio, set the portfolio's Transaction Type Scope to the scope that holds them.
