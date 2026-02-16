from abc import ABC , abstractmethod
from enum import Enum



class FoodType(Enum):
    french = 1 
    american = 2 


class Restaurant(ABC):
    @abstractmethod
    def make_food(self):
        pass
    @abstractmethod
    def make_drink(self):
        pass



class FrenchRestaurant(Restaurant):
    def make_food(self):
        print("cordon bleu")

    def make_drink(self):
        print("Merlot")


class AmericanRestauran(Restaurant):
    def make_food(self):
        print("hamburger")

    def make_drink(self):
        print("cocacola")


class RsetaurantFactory:
    def suggest_reataurant(self, r_type : FoodType):
        if r_type == FoodType.french:
            return FrenchRestaurant()
        else:
            return AmericanRestauran()
        
def dine_at(restaurant : Restaurant):
    print("for dinner we are having :")
    restaurant.make_food()
    restaurant.make_drink()


if __name__ == "__main__":
    factory = RsetaurantFactory()
    suggestion1 = factory.suggest_reataurant(FoodType.french)
    suggestion2 = factory.suggest_reataurant(FoodType.american)


    dine_at(suggestion1)
    dine_at(suggestion2)