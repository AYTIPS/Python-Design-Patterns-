from abc import ABC , abstractmethod

class Command(ABC):
    def __Init__(self,command_id: int ):
        self.command_id = command_id

    @abstractmethod
    def execute(self):
            pass 
    

class  OrderAddCommand(Command):
     def execute(self):
          print(f"Addingordder with id {self.command_id}")

    
class OrderPayComman(Command):
     def execute(self):
          print(f"Paying for order with ID {self.command_id}")


class CommandProcessor:
     queue = []
     def add_to_queue(self,command: Command):
          self.queue.append(command)

     def process_commands(self):
        [item.execute() for item in self.queue]
        self.queue = []

if __name__ == "__main__":
     processor = CommandProcessor()
     processor.add_to_queue(OrderAddCommand())
     processor.add_to_queue(OrderAddCommand())
    
     processor.process_commands()

