from typing import Dict, List, Optional
from src.models.book import Book, BookStatus

class InventoryService:
    def __init__(self):
        self._books: Dict[str, Book] = {}

    def add_book(self, book: Book) -> None:
        if book.isbn in self._books:
            raise ValueError(f"Book with ISBN {book.isbn} already exists.")
        self._books[book.isbn] = book

    def remove_book(self, isbn: str) -> None:
        if isbn not in self._books:
            raise ValueError(f"Book with ISBN {isbn} does not exist.")
        if self._books[isbn].status == BookStatus.BORROWED:
            raise ValueError("Cannot remove a borrowed book.")
        del self._books[isbn]

    def get_book(self, isbn: str) -> Optional[Book]:
        return self._books.get(isbn)

    def search_books(self, query: str) -> List[Book]:
        query = query.lower()
        return [
            book for book in self._books.values()
            if query in book.title.lower() or query in book.author.lower()
        ]
        
    def update_status(self, isbn: str, status: BookStatus) -> None:
        book = self.get_book(isbn)
        if book:
            book.status = status\n