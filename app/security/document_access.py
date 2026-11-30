DOCUMENT_POLICIES = {
    "work_from_home.txt": {"employee", "finance_admin", "hr_admin"},
    "leave_policy.txt": {"employee", "finance_admin", "hr_admin"},
    "expense_policy.txt": {"employee", "finance_admin", "hr_admin"},
    "hr_compensation.txt": {"hr_admin"},
}


def can_access_document(
    document_name: str,
    user_role: str,
) -> bool:
    allowed_roles = DOCUMENT_POLICIES.get(document_name, set())

    return user_role in allowed_roles