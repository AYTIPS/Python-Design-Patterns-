class AlphabeticalOrderIterator:
    def __init__(self, words, reverse: bool = False):
        self.collection = sorted(words)
        self.reverse = reverse
        self.position = len(words) - 1 if reverse else 0 
    def next(self):
        value = self.collection[self.position]
        self.position += -1 if self.reverse else 1 
        return value 
    
    def has_next(self):
        if self.reverse and self.position > -1:
            return True
        elif not self.reverse and self.position < len(self.collection):
            return True 
        else: 
            return False 
        
class WordsCollection:
    def __init__(self, collection):
        self.collection = collection 

    def get_iterator(self):
        return AlphabeticalOrderIterator(self.collection)
    def reverse_iterator(self):
        return AlphabeticalOrderIterator(self.collection, True)
    


if __name__ == "__main__":
    collection = WordsCollection(["john", "Alice", "Michael", "Carol"])
    iteartor = collection.get_iterator()
    reverse_iterator = collection.reverse_iterator()


    while iteartor.has_next():
        print(iteartor.next)

    print()

    while iteartor.has_next():
        print(reverse_iterator.next())


