class WordDictionary:
    def __init__(self):
        self.root = {}

    def addWord(self, word: str) -> None:
        cur = self.root
        for ch in word:
            cur = cur.setdefault(ch, {})
        cur["#"] = True

    def search(self, word: str) -> bool:
        # Fast path: iterative loop when there are no wildcards
        if "." not in word:
            cur = self.root
            for ch in word:
                if ch not in cur:
                    return False
                cur = cur[ch]
            return "#" in cur

        def dfs(i: int, node: dict) -> bool:
            if i == len(word):
                return "#" in node
            ch = word[i]
            if ch == ".":
                return any(
                    dfs(i + 1, nxt)
                    for k, nxt in node.items()
                    if k != "#"
                )
            return ch in node and dfs(i + 1, node[ch])

        return dfs(0, self.root)
        