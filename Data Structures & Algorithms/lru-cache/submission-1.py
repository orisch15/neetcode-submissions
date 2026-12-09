class Node:
    def __init__(self, key, val = 0):
        self.key = key
        self.val = val
        self.next = self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        #create dummy nodes
        self.left, self.right = Node(0), Node(0)
        self.left.next, self.right.prev = self.right, self.left
        # remove from anywhere
    def remove(self, node):
        before, after = node.prev, node.next
        before.next, after.prev = after, before
        # insert at first (before right)
    def insert(self, node):
        before = self.right.prev
        node.prev, node.next = before, self.right
        before.next = node
        self.right.prev = node
    
    def get(self, key: int) -> int:
        if key in self.cache:
            # we need to advence it because we used it
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        return -1    
    def put(self, key: int, value: int) -> None:
        # we gonne to create new Node either way
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])

        # now check size, by the size of cache
        if len(self.cache) > self.capacity:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]


        
