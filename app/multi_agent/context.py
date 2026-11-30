from dataclasses import dataclass


@dataclass(frozen=True)
class RequestContext:
    employee_id: int
    employee_code: str
    role: str