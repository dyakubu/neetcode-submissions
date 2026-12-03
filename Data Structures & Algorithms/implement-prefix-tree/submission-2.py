class TrieNode:
    def __init__(self, val, children=None, is_terminal=False):
        self.val = val
        self.children = children if children else [None] * 26
        self.is_terminal = is_terminal

    # Add a child node to the current node. Return the newly added child
    # No-op if the child already exists
    def add_child(self, child):
        i = self.get_index(child)
        if self.children[i] is None:
            self.children[i] = TrieNode(child)
        return self.children[i]

    def get_child(self, child):
        i = self.get_index(child)
        if self.children[i] is None:
            return None
        return self.children[i]


    # Return the index of a character in a 26 letter array
    def get_index(self, char):
        return ord(char) - ord('a')

class PrefixTree:

    def __init__(self):
        self.root = TrieNode("ROOT")
        
    def insert(self, word: str) -> None:

        def _insert_helper(node, start, stop):
            if start == stop:
                node.is_terminal = True
                return
            cur = word[start]
            child = node.add_child(cur)
            node = child
            _insert_helper(child, start+1, stop)

        _insert_helper(self.root, 0, len(word))
    
    def _search_helper(self, node, word, start, stop, prefix_only=False):
        if start == stop:
            if not prefix_only:
                return node.is_terminal
            return True
        cur = word[start]
        child = node.get_child(cur)
        if not child:
            return False
        return self._search_helper(child, word, start+1, stop, prefix_only)


    def search(self, word: str) -> bool:
        return self._search_helper(self.root, word, 0, len(word))
        
        
    def startsWith(self, prefix: str) -> bool:
        return self._search_helper(self.root, prefix, 0, len(prefix), prefix_only=True)
        
        