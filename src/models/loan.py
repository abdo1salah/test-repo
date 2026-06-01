from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Loan:
    loan_id: str
    book_isbn: str
    user_id: str
    borrow_date: datetime
    due_date: datetime
    return_date: Optional[datetime] = None
    fine_paid: bool = False\n