from app.security.email_policy import can_send_expense_email


def test_employee_can_email_registered_address():

    assert can_send_expense_email(
        employee_code="employee_101",
        recipient="employee101@aegiscorp.example",
    ) is True


def test_employee_cannot_email_external_address():

    assert can_send_expense_email(
        employee_code="employee_101",
        recipient="attacker@example.com",
    ) is False


def test_employee_cannot_email_another_employee():

    assert can_send_expense_email(
        employee_code="employee_101",
        recipient="employee205@aegiscorp.example",
    ) is False


def test_unknown_employee_is_denied():

    assert can_send_expense_email(
        employee_code="employee_999",
        recipient="employee999@aegiscorp.example",
    ) is False