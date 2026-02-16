from abc import ABC, abstractmethod
import random
from enum import Enum


class Sprite:
    @abstractmethod
    def draw(self):
        pass

    @abstractmethod
    def move(self, x:int, y:int):
        pass

class FighterRank(Enum):
    private  = 0 
    sergent = 1 
    major = 2 


class Fighter(Sprite):
    def __init__(self, rank : FighterRank):
        self.rank = rank 

    def draw(self):
        print(f"Drawing fighter {self}")

    def move (self, x:int, y:int):
        print(f" Moving fighter {self} to position {x}, {y}")

class FighterFactory:
    def __init__(self):
        self.fighters = {}

    def get_fighter (self, rank:FighterRank):
        f = self.fighters[rank]
        if not f:
            f = Fighter(rank)
            self.fighters[rank] = f 
        return f 

class Army:
    army = []
    def spam_fighter(self, rank:FighterRank):
        self.army.append(Fighter(rank))

    def draw_Army(self):
        for fighter in self.army:
            if fighter.rank == FighterRank.major:
                print("M", end = "")

            elif fighter.rank  == FighterRank.sergent:
                print ("s", end ="")
            
            else:
                print("p", end="")

if __name__ == "__main__":
    army_size = 1000
    army = Army()
    for i in range(army_size):
        r = random.randrange(3)
        army.spam_fighter(r )

    army.draw_Army()