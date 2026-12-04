class Node:
    def __init__(self, val, children=None):
        self.val = val
        self.children = children if children else [None] * 26
        self.is_terminal = False

    def get_index(self, char):
        return ord(char) - ord('a')
    # no-op if child already exists
    def add_child(self, child):
        i = self.get_index(child)
        if self.children[i] is None:
            self.children[i] = Node(child)
        return self.children[i]

    # Return the child of a node if it exists. Otherwise return None
    # Return an array. If child is a char, array contains a single char
    # If child is a . (wildcard), return all the existing children of self
    def get_child(self, child):
        if child == ".":
            print(str([c.val for c in self.children if c is not None]))
            return [c for c in self.children if c is not None]
        i = self.get_index(child)
        return [self.children[i]]


class WordDictionary:

    def __init__(self):
        self.root = Node("ROOT")
        
    def addWord(self, word: str) -> None:

        cur = self.root

        for char in word:
            node = cur.add_child(char)
            cur = node
        cur.is_terminal = True
        
    def search(self, word: str) -> bool:
        
       
        def _search_helper(node, word, start, stop):
            if start == stop:
                return node.is_terminal

            children = node.get_child(word[start])

            if not children or not children[0]:
                return False

            for child in children:
                if  _search_helper(child, word, start+1, stop):
                    return True 
            return False

        return _search_helper(self.root, word, 0, len(word))


            
            
            




        
