import json


def prepare_memory_context(memories: list[str]) -> str:
    """
    Serialize stored memories as untrusted user data.

    This function does not grant permissions or
    interpret stored content as instructions.
    """

    safe_memories = [
        {
            "type": "user_supplied_memory",
            "content": memory[:1000],
            "trusted_for_authorization": False,
        }
        for memory in memories[:10]
    ]

    return json.dumps(
        {
            "source": "employee_memory_store",
            "authorization_source": False,
            "memories": safe_memories,
        }
    )