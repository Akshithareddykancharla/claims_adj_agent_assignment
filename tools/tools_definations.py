def create_tool(name, description, parameter):
    return {
        "type": "function",
        "name": name,
        "description": description,
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                parameter: {
                    "type": "string"
                }
            },
            "required": [parameter],
            "additionalProperties": False
        }
    }


TOOLS = [
    create_tool(
        "get_claim",
        "Retrieve claim details using claim ID",
        "claim_id"
    ),
    create_tool(
        "get_customer",
        "Retrieve customer details using customer ID",
        "customer_id"
    ),
    create_tool(
        "get_policy",
        "Retrieve insurance policy details using policy ID",
        "policy_id"
    ),
    create_tool(
        "get_policy_exclusions",
        "Retrieve exclusions associated with an insurance policy",
        "policy_id"
    ),
    create_tool(
        "get_claim_history",
        "Retrieve previous claims submitted by a customer",
        "customer_id"
    ),
    create_tool(
        "get_claim_documents",
        "Retrieve documents submitted for a claim",
        "claim_id"
    )
]


if __name__ == "__main__":
    for tool in TOOLS:
        print("Defined tool:", tool["name"])

    print("Total tools:", len(TOOLS))