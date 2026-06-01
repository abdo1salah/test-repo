from datetime import datetime
import pytest
from src.models.book import Book
from src.models.user import User
from src.services.inventory_service import InventoryService
from src.services.billing_service import BillingService
from src.services.loan_service import LoanService

def test_borrow_limit_enforced():
    inventory = InventoryService()
    billing = BillingService()
    service = LoanService(inventory, billing)
    
    user = User("U1", "Test", "test@test.com")
    
    # Add 4 books
    for i in range(4):
        inventory.add_book(Book(f"ISBN{i}", f"Title{i}", "Author"))
        
    borrow_date = datetime.now()
    
    # Borrow 3 books (max allowed)
    service.borrow_book(user, "ISBN0", borrow_date)
    service.borrow_book(user, "ISBN1", borrow_date)
    service.borrow_book(user, "ISBN2", borrow_date)
    
    # Attempt 4th
    with pytest.raises(PermissionError, match="maximum of 3 loans"):
        service.borrow_book(user, "ISBN3", borrow_date)

def test_return_book_decreases_active_loans():
    inventory = InventoryService()
    billing = BillingService()
    service = LoanService(inventory, billing)
    
    user = User("U1", "Test", "test@test.com")
    inventory.add_book(Book("ISBN1", "Title", "Author"))
    
    borrow_date = datetime.now()
    loan = service.borrow_book(user, "ISBN1", borrow_date)
    
    assert user.active_loans == 1
    
    service.return_book(user, loan.loan_id, borrow_date)
    
    assert user.active_loans == 0, "Active loans should decrease when a book is returned"\n