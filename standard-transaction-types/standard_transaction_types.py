"""Load the standard transaction types into a LUSID domain with fbnconfig.

The helper loads the properties, sides and transaction types into TRANSACTION_TYPE_SCOPE.
To use the types in a portfolio, set its Transaction Type Scope to TRANSACTION_TYPE_SCOPE.
You can run the helper more than once. It does not delete anything.
If the scope already holds an item with the same name or alias that the helper did not load,
the load stops with an error and does not replace the item.

Use it from a notebook:

    import sys
    sys.path.insert(0, "../../../standard-transaction-types")
    from standard_transaction_types import TRANSACTION_TYPE_SCOPE, load_standard_transaction_types

    load_standard_transaction_types(api_factory)
"""

import json
from pathlib import Path

import fbnconfig

FILE = Path(__file__).resolve().parent / "data" / "fbnconfig" / "FINBOURNE_RECOMMENDED_TXN_TYPES.json"

# All notebooks use this scope for the standard properties, sides and transaction types.
# It is also the fbnconfig deployment ID.
TRANSACTION_TYPE_SCOPE = "FINBOURNE_RECOMMENDED_TXN_TYPES"


def load_standard_transaction_types(api_factory):
    """Deploy the standard properties, sides and transaction types into the domain with fbnconfig.

    Everything that the file creates goes into TRANSACTION_TYPE_SCOPE.
    fbnconfig records the deployed resources under the deployment ID TRANSACTION_TYPE_SCOPE.
    The load does not delete other sides or transaction types in the scope.
    """
    text = FILE.read_text()
    # Replace the scope in each property key with TRANSACTION_TYPE_SCOPE, for example in Properties[Transaction/Example/Commission].
    for resource in json.loads(text)["resources"]:
        if resource["resourceType"] == "DefinitionResource":
            value = resource["value"]
            text = text.replace(
                f'{value["domain"]}/{value["scope"]}/{value["code"]}',
                f'{value["domain"]}/{TRANSACTION_TYPE_SCOPE}/{value["code"]}',
            )

    dump = json.loads(text)
    # Replace the deployment ID in the file with TRANSACTION_TYPE_SCOPE.
    dump["deploymentId"] = TRANSACTION_TYPE_SCOPE
    # Replace the scope of each property, side and transaction type with TRANSACTION_TYPE_SCOPE.
    for resource in dump["resources"]:
        if resource["resourceType"] in ("DefinitionResource", "SideResource", "TransactionTypeResource"):
            resource["value"]["scope"] = TRANSACTION_TYPE_SCOPE

    # Authenticate to fbnconfig using finbourne-sdk session credentials
    return fbnconfig.deploy(
        fbnconfig.undump_deployment(dump),
        api_factory.get_api_configuration().host,
        api_factory.get_api_configuration().access_token,
        write_control=0,  # 1=upsert, 2=no-update, 4=no-delete, 8=delete-if-owned
    )
