class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def search(self, word: str) -> bool:
        # 定義 DFS 輔助函數
        # index: 目前在找 word 的第幾個字元
        # node: 目前走到 Trie 的哪個節點
        def dfs(index, node):
            # 如果字元都找完了，檢查最後停下的節點是不是單字結尾
            if index == len(word):
                return node.is_end
            
            char = word[index]
            
            if char == ".":
                # 遇到萬用字元：遍歷當前節點的「所有」子節點
                for child_node in node.children.values():
                    # 只要其中一條路走得通，就代表匹配成功
                    if dfs(index + 1, child_node):
                        return True
                # 所有子節點都走不通
                return False
                
            else:
                # 遇到一般字元：跟普通的 Trie 搜尋一樣
                if char not in node.children:
                    return False
                # 繼續往下找下一個字元
                return dfs(index + 1, node.children[char])
        
        # 從第 0 個字元、root 節點開始啟動 DFS
        return dfs(0, self.root)
