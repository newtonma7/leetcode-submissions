class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False
        self.word = ""

class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        '''
        u:
            how does a trie come into play here + the dfs?
        m:
            trie + dfs to find words
        p:
            generate trie with the words list
            implement search function for the trie

            dfs to explore candidate words in the matrix
                track r, c, trienode
                visited set

                base case: 
                    invalid row, col, i len exceed
                    char doesnt match

                iterative step:
                    if we search curr with trie function is true, add to ans
                    else increment i to continue check

                    dfs surrounding with incremented i and check

                    remove to backtrack + return false
        '''
        root = TrieNode()

        visited = set()
        ROWS = len(board)
        COLS = len(board[0])

        ans = []

        for word in words:
            curr = root
            for c in word:
                if c not in curr.children:
                    curr.children[c] = TrieNode()
                curr = curr.children[c]
            curr.end = True
            curr.word = word

        def dfs(r, c, node):
            if r >= ROWS or c >= COLS or r < 0 or c < 0 or (r,c) in visited:
                return

            if board[r][c] not in node.children:
                return 

            node = node.children[board[r][c]]

            if node.end:
                ans.append(node.word)
                node.end = False
            
            visited.add((r,c))

            dfs(r+1, c, node)
            dfs(r, c+1, node)
            dfs(r-1, c, node)
            dfs(r, c-1, node)
            
            visited.remove((r,c))
            return 
        
        for r in range(ROWS):
            for c in range(COLS):
                dfs(r,c, root)

        return ans

            

                        

