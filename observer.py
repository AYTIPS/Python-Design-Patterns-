from abc import ABC, abstractmethod

class EventListener(ABC):
    @abstractmethod 
    def update (self, event_type: str , file ):
        pass 



class EventManager:
     def __init__(self, operations):
         self.operations = operations 
         self.listeners = {}
         for op in operations:
            self.listeners[op] = []


     def subscriber(self, event_type : str , listener: EventListener):
        users = self.listeners[event_type]
        users.append(listener)
    
     def un_subscriber(self, event_type : str , listener: EventListener):
        users = self.listeners[event_type]
        users.remove(listener)

     def notify(self, event_type, file):
         users = self.listeners[event_type]
         [u.update(event_type,file) for u in users ]

class Editor:
    events = EventManager(["open", "save"])
    file = None

    def open_file(self, file):
        self.file = file 
        print(f"Editor: opening file {file}")
        self.events.notify("open", file)

    def save_file(self):
        print(f"Editor: saving file {self.file}")
        self.events.notify("save", self.file)


class EmailNotification(EventListener):
    def __init__(self, email):
        self.email = email
    
    def update(self, event_type: str, file):
        print(f"Email to {self.email} Someone has performed {event_type} operation on the file")


class Logger(EventListener):
    def __init__(self, log_file):
        self.log_file = log_file

    def update(self, event_type: str, file):
        print(f"Save to log {self.log_file} Someone has performed {event_type} operation on the file")
        
if __name__ == "__main__":
    editor = Editor()

    email_listener = EmailNotification("test@gmail.com")
    log_listener = Logger("path/to/log/file.txt")

    editor.events.subscriber("open", log_listener)
    editor.events.subscriber("save", log_listener)
    editor.events.subscriber("save", email_listener)

    editor.open_file("test.txt")
    editor.save_file()

