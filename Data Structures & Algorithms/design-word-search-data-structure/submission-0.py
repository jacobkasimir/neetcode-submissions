class Node:
    def __init__(self):
        self.c = {}
        self.is_end = False  # 1. Track end of a valid word


class WordDictionary:
    def __init__(self):
        self.root = Node()

    def addWord(self, word: str) -> None:
        cur = self.root
        for char in word:
            if char not in cur.c:
                cur.c[char] = Node()
            cur = cur.c[char]
        cur.is_end = True  # Mark word completion

    def search(self, word: str) -> bool:
        def dfs(index: int, node: Node) -> bool:
            if index == len(word):
                return node.is_end  # 3. Only True if a full word ends here

            char = word[index]
            if char == ".":
                # 2. Try every possible child path
                return any(dfs(index + 1, child) for child in node.c.values())

            if char not in node.c:
                return False
            return dfs(index + 1, node.c[char])

        return dfs(0, self.root)