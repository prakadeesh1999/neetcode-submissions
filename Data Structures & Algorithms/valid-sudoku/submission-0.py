class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # Row traversal -> row check
        for r in range(9):
            r_seen = set()
            for c in range(9):
                if board[r][c] != ".":
                    if board[r][c] in r_seen:
                        return False
                    r_seen.add(board[r][c])
        
        # Col traversal -> col check
        for c in range(9):
            c_seen = set()
            for r in range(9):
                if board[r][c] != ".":
                    if board[r][c] in c_seen:
                        return False
                    c_seen.add(board[r][c])
        
        # Box traversal 
        for box_row in range(0,3):
            for box_col in range(0,3):
                start_row = box_row*3
                start_col = box_col*3
                box_seen = set()
                for row in range(start_row, start_row+3):
                    for col in range(start_col, start_col+3):
                        if board[row][col] != ".":
                            if board[row][col] in box_seen:
                                return False
                            box_seen.add(board[row][col])
        return True