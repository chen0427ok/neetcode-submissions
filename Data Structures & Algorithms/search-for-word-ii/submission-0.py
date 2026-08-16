class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        ROWS, COLS = len(board), len(board[0])
        res = set() # 用 set 避免同一個字在棋盤上被找到兩次
        
        def dfs(r, c, word_idx, word):
            # 如果索引等於單字長度，代表整個字都找完了
            if word_idx == len(word):
                return True
                
            # 邊界檢查、是否已拜訪過('#')、字元是否匹配
            if (r < 0 or r >= ROWS or c < 0 or c >= COLS or
                board[r][c] != word[word_idx] or board[r][c] == '#'):
                return False
                
            # 標記為已拜訪
            temp = board[r][c]
            board[r][c] = '#'
            
            # 往四個方向繼續找下一個字母
            found = (dfs(r + 1, c, word_idx + 1, word) or
                     dfs(r - 1, c, word_idx + 1, word) or
                     dfs(r, c + 1, word_idx + 1, word) or
                     dfs(r, c - 1, word_idx + 1, word))
                     
            # 回溯：恢復狀態
            board[r][c] = temp
            return found

        for word in words:
            found = False
            for r in range(ROWS):
                for c in range(COLS):
                    if board[r][c] == word[0] and dfs(r, c, 0, word):
                        res.add(word)
                        found = True
                        break # 這個單字找到了，換下一個單字
                if found:
                    break
                    
        return list(res)