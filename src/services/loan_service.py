from datetime import datetime, timedelta
from typing import Dict, List
import uuid
from src.models.book import BookStatus
from src.models.loan import Loan
from src.models.user import User
from src.services.inventory_service import InventoryService
from src.services.billing_service import BillingService

class LoanService:
    MAX_LOANS_PER_USER = 3
    LOAN_DURATION_DAYS = 14

    def __init__(self, inventory: InventoryService, billing: BillingService):
        self.inventory = inventory
        self.billing = billing
        self._loans: Dict[str, Loan] = {}
        self._active_loans_by_user: Dict[str, List[str]] = {}

    def borrow_book(self, user: User, isbn: str, borrow_date: datetime) -> Loan:
        if not user.is_active:
            raise PermissionError("User account is suspended.")
            
        # BUG 3: Borrow limit check uses ">" instead of ">="
        if user.active_loans > self.MAX_LOANS_PER_USER:
            raise PermissionError(f"User has reached the maximum of {self.MAX_LOANS_PER_USER} loans.")
            
        if user.outstanding_fines > 10.0:
            raise PermissionError("User has outstanding fines exceeding the limit.")

        book = self.inventory.get_book(isbn)
        if not book:
            raise ValueError(f"Book with ISBN {isbn} not found.")
            
        if book.status != BookStatus.AVAILABLE:
            raise ValueError("Book is not available for borrowing.")

        due_date = borrow_date + timedelta(days=self.LOAN_DURATION_DAYS)
        loan_id = str(uuid.uuid4())
        
        loan = Loan(
            loan_id=loan_id,
            book_isbn=isbn,
            user_id=user.user_id,
            borrow_date=borrow_date,
            due_date=due_date
        )
        
        self._loans[loan_id] = loan
        self.inventory.update_status(isbn, BookStatus.BORROWED)
        user.active_loans += 1
        
        if user.user_id not in self._active_loans_by_user:
            self._active_loans_by_user[user.user_id] = []
        self._active_loans_by_user[user.user_id].append(loan_id)
        
        return loan

    def return_book(self, user: User, loan_id: str, return_date: datetime) -> None:
        if loan_id not in self._loans:
            raise ValueError("Loan not found.")
            
        loan = self._loans[loan_id]
        if loan.return_date is not None:
            raise ValueError("Book already returned.")
            
        if loan.user_id != user.user_id:
            raise PermissionError("Cannot return a book borrowed by another user.")

        loan.return_date = return_date
        
        # Calculate and apply fines
        fine = self.billing.calculate_fine(loan, return_date)
        if fine > 0:
            self.billing.apply_fine(user, fine)
            
        self.inventory.update_status(loan.book_isbn, BookStatus.AVAILABLE)
        
        # BUG 4: Fails to decrease user.active_loans when book is returned
        # missing: user.active_loans -= 1
        
        if loan_id in self._active_loans_by_user.get(user.user_id, []):
            self._active_loans_by_user[user.user_id].remove(loan_id)\n