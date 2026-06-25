# abstract class in python
# the class which has the complex implementation and logic when we want to hide the logical implementation we call it as the abstarct class
from abc import ABC, abstractmethod
class Emp(ABC):

    @abstractmethod
    def sector(self):
        pass

class govtemployee(Emp):
    # Overriding abstract method
    def sector(self):
        print("I work in Government sector")

class PrivateEmployee(Emp):
    # Overriding abstract method
    def sector(self):
        print("I work in Private sector")
emp1 = govtemployee()
emp2 = PrivateEmployee()
emp1.sector()
emp2.sector()

    