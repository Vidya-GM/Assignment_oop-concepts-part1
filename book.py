from author import Author

class Book:
    def __init__(self, name: str, author: Author, price: float, qty: int = 0):  # instance method
        self._name = name
        self._author = author
        self._price = price
        self._qty = qty 

    def get_name(self):
        return self._name
    
    def get_author(self):
        return self._author
    
    def get_price(self):
        return self._price
    
    def get_qty(self):
        return self._qty
    
    def get_author_name(self):
        return self._author.get_name()
    
    def get_author_email(self):
        return self._author.get_email()
    
    def set_qty(self, qty: int):
        self._qty = qty
        return self._qty
    
    def set_price(self, price: float):
        self._price = price
        return self._price
    
    def __str__(self) -> str:
        # Format the book details for printing
        return (f"Book[name={self._name}, author={self._author}, "
                f"price={self._price}, qty={self._qty}]")