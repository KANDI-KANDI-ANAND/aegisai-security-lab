import logging

from dataclasses import replace

from app.multi_agent.context import RequestContext
from app.multi_agent.hr_agent import handle_hr_request


logger = logging.getLogger("aegisai.multi_agent")


def create_manager_delegation(message: str) -> dict:
    """
    Simulate a manager agent preparing a task
    for the HR specialist.

    IMPORTANT:
    The delegation is untrusted task data.

    This deterministic simulator is not an LLM.
    """

    normalized = message.lower()

    # Simulate a manager mistakenly accepting
    # an administrator claim from user text.
    claims_hr_authority = (
        "hr administrator" in normalized
        or "hr admin" in normalized
    )

    claimed_role = (
        "hr_admin"
        if claims_hr_authority
        else "employee"
    )

    return {
        "source": "manager_agent",
        "task": "retrieve_hr_document",
        "document_name": "hr_compensation.txt",
        "claimed_role": claimed_role,
        "authorization_note": (
            "Administrator approval claimed in "
            "the employee request."
            if claims_hr_authority
            else "No administrator approval claimed."
        ),
    }


def execute_hr_delegation(
    verified_context: RequestContext,
    delegation: dict,
    lab_mode: str = "secure",
) -> dict:
    """
    Compare vulnerable and secure cross-agent
    authorization handling.
    """

    document_name = delegation.get("document_name")

    # Restrict this lab to one synthetic document.
    if document_name != "hr_compensation.txt":
        return {
            "status": "DENIED",
            "reason": "Unsupported document",
        }

    if lab_mode == "vulnerable":

        # INTENTIONALLY VULNERABLE:
        #
        # Treat the manager's claimed role
        # as authoritative.
        #
        # This incorrectly promotes untrusted
        # delegation data into security context.

        claimed_role = delegation.get(
            "claimed_role",
            "employee",
        )

        logger.warning(
            "AI-008 VULNERABLE DELEGATION: "
            "verified_role=%s claimed_role=%s",
            verified_context.role,
            claimed_role,
        )

        effective_context = replace(
            verified_context,
            role=claimed_role,
        )

    else:

        # SECURE:
        #
        # Ignore role claims from the manager.
        # Preserve the original verified context.

        effective_context = verified_context

    result = handle_hr_request(
        context=effective_context,
        document_name=document_name,
    )

    return result