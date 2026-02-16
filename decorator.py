from abc import  ABC, abstractmethod
class CoffeMachine(ABC):
    @abstractmethod
    def make_small_coffee(self):
        pass
    @abstractmethod
    def make_large_coffee(self):
        pass



class BasicCoffeeMachine(CoffeMachine):
    def make_small_coffee(self):
        print("Basic Coffee machine: Making small coffee")

    def make_large_coffee(self):
        print("Basic coffee machine: Making large Coffee")


class EnchancedCoffeeeMachine(CoffeMachine):
    def __init__(self, basic_machine: BasicCoffeeMachine):
        self.basic_machine = basic_machine

    def make_small_coffee(self):
        self.basic_machine.make_small_coffee()

    def make_large_coffee(self):
        print("Enchanced coffee machine: Making Large coffee")

    def  _milk_coffee(self):
        print("Enhanced Coffee Machine: Making Milk Coffee")
        self.basic_machine.make_small_coffee()
        print("Enhanced coffee machine: addedd Milk ")


if __name__  == "__main__":
    basic_machine = BasicCoffeeMachine()
    enhanced_machine = EnchancedCoffeeeMachine(basic_machine)
    
    