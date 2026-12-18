class Solution(object):
    def isValidSudoku(self, board):
        rows = [set() for _ in range(9)]
        columns = [set() for _ in range(9)]
        boards = [[set() for _ in range(3)] for _ in range(3)]

        for row_field in range(len(board)):
            for column_field in range(len(board[row_field])):
                value = board[row_field][column_field]

                if value == ".":
                    continue

                square_row = row_field // 3
                square_column = column_field // 3

                if value in rows[row_field] or value in columns[column_field] or value in boards[square_row][square_column]:
                    return False
                

                rows[row_field].add(value)
                columns[column_field].add(value)
                boards[square_row][square_column].add(value)
            
        
        return True