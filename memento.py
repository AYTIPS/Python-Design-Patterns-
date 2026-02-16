from dataclasses import dataclass

@dataclass
class Memento:
    state: str 

class Originator:
    def __init__(self, state):
        self.state = state 

    def creat_memento(self):
        return Memento(self.state)

    def restore_memto(self, memento: Memento):
        self.state = memento.state
    


class Caretaker:
    memento_list = []

    def savee_state(self, state: Memento):
        self.memento_list.append(state)
    
    def restore(self, index: int):
        return self.memento_list[index]
    

if __name__ == "__main__":
    originator = Originator("initial state ")
    caretaker = Caretaker()

    caretaker.savee_state(originator.creat_memento())
    print(f"CURRENT STATE IS {originator.state}")

    originator.state = "state 1 "
    caretaker.savee_state(originator.creat_memento())
    print(f"CURRENT STATE IS {originator.state}")


    originator.state = "state 2 "
    caretaker.savee_state(originator.creat_memento())
    print(f"CURRENT STATE IS {originator.state}")

    
    originator.restore_memto(caretaker.restore(1))
    print(f"CURRENT STATE IS {originator.state}")

    originator.restore_memto(caretaker.restore(0))
    print(f"CURRENT STATE IS {originator.state}")

    originator.restore_memto(caretaker.restore(2))
    print(f"CURRENT STATE IS {originator.state}")

    





