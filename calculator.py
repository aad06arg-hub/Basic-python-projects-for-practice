# ___________________________________Calculator___________________________________
from abc import ABC, abstractmethod

class Calculator(ABC):
    def __init__(self,a,b):
        self.a = a
        self.b = b

    @abstractmethod
    def calc(self):
        pass

class Addition(Calculator):
    def calc(self):
        return self.a + self.b

class Subtraction(Calculator):
    def calc(self):
        return self.a - self.b

class Multiplication(Calculator):
    def calc(self):
        return self.a * self.b

class Division(Calculator):
    def calc(self):
        if self.a or self.b == 0:
            raise ZeroDivisionError("cannot divide by zero")
        return self.a / self.b
