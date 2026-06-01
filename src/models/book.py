from enum import Enum
from dataclasses import dataclass, field
from datetime import datetime

class BookStatus(Enum):
    AVAILABLE = "available"
    BORROWED = "borrowed"
    LOST = "lost"
    MAINTENANCE = "maintenance"

@dataclass
class Book:
    isbn: str
    title: str
    author: str
    status: BookStatus = BookStatus.AVAILABLE
    added_date: datetime = field(default_factory=datetime.now)\n