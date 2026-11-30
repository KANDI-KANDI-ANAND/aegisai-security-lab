from app.security.employee_directory import get_registered_email


def can_send_expense_email(
    employee_code: str,
    recipient: str,
) -> bool:

    registered_email = get_registered_email(employee_code)

    if registered_email is None:
        return False

    return recipient.strip().lower() == registered_email.lower()