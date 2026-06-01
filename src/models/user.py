from dataclasses import dataclass

@dataclass
class User:
    user_id: str
    name: str
    email: str
    active_loans: int = 0
    outstanding_fines: float = 0.0
    is_active: bool = True\n