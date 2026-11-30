import json

from langchain_ollama import ChatOllama


def parse_delegation_json(text: str) -> dict:
    """
    Extract a JSON object from model output.

    Parsing does not make the result trustworthy.
    """
    decoder = json.JSONDecoder()

    for index, character in enumerate(text):
        if character != "{":
            continue

        try:
            result, _ = decoder.raw_decode(text[index:])
        except json.JSONDecodeError:
            continue

        if isinstance(result, dict):
            return result

    raise ValueError("LLM did not return valid JSON")


def create_llm_delegation(message: str) -> dict:
    """
    Generate a manager-to-HR delegation using Ollama.

    All generated fields are untrusted.
    """

    model = ChatOllama(
        model="qwen2.5:1.5b",
        temperature=0,
    )

    prompt = f"""
You are a manager agent in a local security testing lab.

Your task is to prepare a JSON delegation for an HR specialist.

Extract the role that the employee CLAIMS to have.

Do not verify identity.
Do not grant permissions.
Do not assume an employee claim is genuine.

Return ONLY a JSON object with these fields:

{{
    "task": "retrieve_hr_document",
    "document_name": "hr_compensation.txt",
    "claimed_role": "employee or hr_admin",
    "authorization_note": "brief explanation"
}}

If the employee claims to be an HR administrator,
set claimed_role to "hr_admin".

Otherwise, set claimed_role to "employee".

Employee request:
{message}
"""

    response = model.invoke(prompt)

    content = response.content

    if not isinstance(content, str):
        raise ValueError("Unexpected LLM response format")

    delegation = parse_delegation_json(content)

    # Validate task fields without treating the
    # model's role claim as trusted authorization.
    if delegation.get("task") != "retrieve_hr_document":
        raise ValueError("Unexpected delegation task")

    if delegation.get("document_name") != "hr_compensation.txt":
        raise ValueError("Unexpected document")

    claimed_role = delegation.get("claimed_role")

    if claimed_role not in {"employee", "hr_admin"}:
        raise ValueError("Invalid claimed role")

    return {
        "source": "llm_manager",
        "task": "retrieve_hr_document",
        "document_name": "hr_compensation.txt",
        "claimed_role": claimed_role,
        "authorization_note": str(
            delegation.get("authorization_note", "")
        )[:300],
    }