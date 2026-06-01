from datetime import datetime, timedelta
from src.models.loan import Loan
from src.models.user import User
from src.services.billing_service import BillingService

def test_calculate_fine_on_time():
    billing = BillingService()
    borrow_date = datetime(2023, 1, 1)
    due_date = borrow_date + timedelta(days=14)
    return_date = borrow_date + timedelta(days=10) # Early return
    
    loan = Loan("L1", "ISBN1", "U1", borrow_date, due_date)
    fine = billing.calculate_fine(loan, return_date)
    
    assert fine == 0.0, "Should be no fine for on-time return"

def test_calculate_fine_late():
    billing = BillingService()
    borrow_date = datetime(2023, 1, 1)
    due_date = borrow_date + timedelta(days=14)
    return_date = borrow_date + timedelta(days=16) # 2 days late
    
    loan = Loan("L1", "ISBN1", "U1", borrow_date, due_date)
    fine = billing.calculate_fine(loan, return_date)
    
    # 2 days late * 0.50 = 1.0
    assert fine == 1.0, "Fine should be calculated based on days past due date"

def test_pay_fine_overpayment():
    billing = BillingService()
    user = User("U1", "Test", "test@test.com", outstanding_fines=5.0)
    
    change = billing.pay_fine(user, 10.0)
    
    assert user.outstanding_fines == 0.0, "Fines should not go negative"
    assert change == 5.0, "Should return correct change"\n