from dataclasses import dataclass



@dataclass
class DisplayDataType:
    index:float
    data: str


class DisplayData:
    def __init__(self, display_data: DisplayDataType):
        self.display_data = display_data

    
    def show_data(self):
        print(f"3rd party fuctionality :{self.display_data.index} - {self.display_data.data}")
              

@dataclass
class DatabaseDataType:
    position: int 
    amount : int 
    

class StoreDatabaseData:
    def __ini__(self, database_data: DatabaseDataType):
        self.database_data = database_data

    def store_data(self, data):
        print(f"Database data stored:{self.database_data.position}-{self.database_data.amount}")


class DisplayAdapter(StoreDatabaseData, DisplayData):
    def __init__(self, data):
        self.data = data

    def store_data(self):
        print("call ot code but we use 3rd party code")
        for item in self.data:
            ddt =  DisplayDataType(float(item.position), str(item.amount))
            self.display_data = ddt
            self.show_data()

def generate_data():
    data = List()
    data.append(DatabaseDataType(2, 2))
    data.append(DatabaseDataType(3, 7))
    data.append(DatabaseDataType(9, 1))
    return data

if __name__ == "__main__":
    adapter = DisplayAdapter(generate_data())
    adapter.store_data()