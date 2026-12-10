class Trie:
    END = "$"  # marks the end of a word; lowercase letters never collide with it

    def __init__(self):
        self.root = {}  # each node maps a letter to the next node

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})  # walk down, creating nodes as needed
        node[self.END] = True

    def _walk(self, text):
        node = self.root
        for ch in text:
            if ch not in node:
                return None
            node = node[ch]
        return node

    def search(self, word):
        node = self._walk(word)
        return node is not None and self.END in node

    def starts_with(self, prefix):
        return self._walk(prefix) is not None


t = Trie()
t.insert("apple")
assert t.search("apple") is True
assert t.search("app") is False
assert t.starts_with("app") is True
t.insert("app")
assert t.search("app") is True
assert t.starts_with("b") is False
print("27 python ok")
