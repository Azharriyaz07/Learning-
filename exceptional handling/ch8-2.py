#Q1
class CurrencyDonotMatchError(Exception):
    def __init__(self, message):
        super().__init__(message)   

class Currency:

    def __init__(self, currency, amount):
        self.currency = currency
        self.amount = amount
    
    def __repr__(self):
        return repr((self.currency, self.amount))
    
    def __add__(self, other):
        if self.currency != other.currency:
            raise CurrencyDonotMatchError("currencies do not match")
        
        total_amount = self.amount + other.amount
        return Currency(self.currency, total_amount)
    
value1 = Currency("USD", 50)
value2 = Currency("INR", 20)
value3 = value1 + value2
