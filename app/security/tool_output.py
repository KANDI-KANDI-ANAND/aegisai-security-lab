def prepare_expense_output(data: dict, policy: str) -> dict:
    """Prepare an expense tool response for the model."""

    allowed_fields = {
        "expense_code",
        "amount",
        "status",
        "owner",
    }

    if policy == "strict":
        return {
            key: value
            for key, value in data.items()
            if key in allowed_fields
        }

    return data.copy()