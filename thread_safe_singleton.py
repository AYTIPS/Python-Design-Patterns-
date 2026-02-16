from threading import Thread,Lock
import time


class Singleton(type):
    _instances = {}
    _lock = Lock()

    def __call__(self, *args,  **kwds) :
        with self._lock:
            if self not in self._instances:
                instance = super().__call__(*args, **kwds)
                time.sleep(1 )
                self._instances[self] = instance
        return self._instances[self] 
    

class NetworkDriver(metaclass= Singleton):
    def log(self):
        print(f"{self}\n")

def ccreat_singleton():
    singleton = NetworkDriver()
    singleton.log()
    return singleton


if __name__ == "__main__":
    # s1 = ccreat_singleton()
    # s2 = ccreat_singleton()
        


    #Multithread 
    p1 = Thread(target=ccreat_singleton)
    p2 = Thread(target=ccreat_singleton)
    p1.start()
    p2.start()