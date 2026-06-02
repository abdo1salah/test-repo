from datetime import datetime
from src.models.loan import Loan
from src.models.user import User

class BillingService:
    DAILY_FINE_RATE = 0.50

    def calculate_fine(self, loan: Loan, return_date: datetime) -> float:
        """Calculate fine for overdue books."""
        if not loan:
            return 0.0
            
        # BUG 1: The logic should be (return_date - loan.due_date).days
        # But here it subtracts borrow_date instead of due_date! 
        days_late = (return_date - loan.due_date).days
        
        if days_late > 0:
            return days_late * self.DAILY_FINE_RATE
        return 0.0

    def apply_fine(self, user: User, amount: float) -> None:
        if amount > 0:
            user.outstanding_fines += amount

    def pay_fine(self, user: User, amount: float) -> float:
        """Pays the fine and returns the change, if any."""
        if amount <= 0:
            raise ValueError("Payment amount must be positive.")
        
        user.outstanding_fines -= amount
        
        # BUG 2: Doesn't handle overpayment correctly. If outstanding_fines goes negative, 
        # it should return the change and set outstanding_fines to 0.
        if user.outstanding_fines < 0:
            # Return the change
            change = -user.outstanding_fines
            user.outstanding_fines = 0
            return change
        return 0.0