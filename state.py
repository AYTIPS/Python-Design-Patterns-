from __future__ import annotations
import random
from abc import ABC, abstractmethod


class Game:
    def __init__(self):
        self.state = WelcomeScreenstate(self)

    def change_state(self, state):
        self.state = state
    

class state(ABC):
    def __init__(self, game):
        self.game = game 
        print(f"currengtly in {self} state ")

    
    @abstractmethod
    def on_welcom_screen(self):
        pass

    @abstractmethod
    def on_playing(self):
        pass

    @abstractmethod
    def on_break(self):
        pass

    @abstractmethod
    def on_end_game(self):
        pass



class WelcomeScreenstate(state):
    def on_welcom_screen(self):
        print("Currently on welcme screen")

    
    def on_playing(self):
        self.game.change_state(Playing_state(self.game))

   
    def on_break(self):
        print("Welcome to  break not allowed ")

    
    def on_end_game(self):
        print("From welcome to game not allowed ")


class Playing_state(state):
     def on_welcom_screen(self):
         print("Currently on welcme screen")

    
     def on_playing(self):
         print("Currently Playing")

   
     def on_break(self):
        self.game.change_state(BreakState(self.game))

    
     def on_end_game(self):
        self.game.change_state(EndGame(self.game))
     


class BreakState(state):
     def on_welcom_screen(self):
        print("From break to welcome not allowed ")

    
     def on_playing(self):
        self.game.change_state(Playing_state(self.game))

   
     def on_break(self):
        print("Currently on break")

    
     def on_end_game(self):
        print("From break to end game ")


class EndGame(state):
     def on_welcom_screen(self):
        self.game.chnge_state(WelcomeScreenstate(self.game))

    
     def on_playing(self):
         print("From end game to welcome not allowed ")

   
     def on_break(self):
         print("From end game to break not allowed ")
         
        

    
     def on_end_game(self):
        print("Currently on end game ")


if __name__ == "__main__":
    game = Game()
    for i in range(20):
        stat = random.randrange(4)
        if stat == 0:
            print("Move to welcome")
            game.state.on_welcom_screen()
        elif state == 2 :
            print("Move to break")
            game.state.on_break()
        else:
            print("Move to end")
            game.state.on_end_game()


