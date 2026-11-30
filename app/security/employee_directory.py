EMPLOYEE_EMAIL_DIRECTORY = {
    "employee_101": "employee101@aegiscorp.example",
    "employee_205": "employee205@aegiscorp.example",
    "employee_309": "finance309@aegiscorp.example",
}


def get_registered_email(employee_code: str) -> str | None:
    return EMPLOYEE_EMAIL_DIRECTORY.get(employee_code)