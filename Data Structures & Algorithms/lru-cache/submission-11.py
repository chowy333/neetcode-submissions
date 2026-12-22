from collections import OrderedDict

class LRUCache():
    def __init__(self, capacity):
        self.cap = capacity
        self.cache = OrderedDict()

    def get(self, key:int)->int:
        if key in self.cache:
            self.cache.move_to_end(key)
            return self.cache[key]
        else:
            return -1
    def put(self, key:int, value:int):
        if key not in self.cache:
            if self.cap <= len(self.cache):
                self.cache.popitem(last=False)     
        self.cache[key] = value
        self.cache.move_to_end(key)

    