from collections import OrderedDict

class LRUCache():
    def __init__(self, capacity):
        self.cap = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        
        val = self.cache[key]
        self.cache.move_to_end(key)
        return val

    def put(self, key, value):

        if key in self.cache:
            self.cache[key] = value
            self.cache.move_to_end(key)
        
        self.cache[key] = value

        if len(self.cache) > self.cap:
            self.cache.popitem(last=False)