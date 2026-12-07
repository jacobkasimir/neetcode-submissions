class PrefixTree:

    def __init__(self):
        self.root = Node()

    def insert(self, word: str) -> None:
        cur = self.root

        for x in word:
            if x not in cur.c:
                cur.c[x] = Node()
            cur = cur.c[x]
        
        cur.end = True


    def search(self, word: str) -> bool:
        cur = self.root

        for x in word:
            if x not in cur.c:
                return False
            cur = cur.c[x]
        return cur.end

    def startsWith(self, prefix: str) -> bool:
        cur = self.root

        for x in prefix:
            if x not in cur.c:
                return False
            cur = cur.c[x]
        return True
        
class Node:
    def __init__(self):
        self.c = dict()
        self.end = False