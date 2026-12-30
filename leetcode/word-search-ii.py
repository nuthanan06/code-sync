class Node:
    def __init__(self):
        self.map = {}
        self.word = None


class Solution(object):
    def findWords(self, board, words):
        root = Node()
        for word in words:
            node = root
            for char in word:
                if char not in node.map:
                    node.map[char] = Node()
                node = node.map[char]
            node.word = word

        rows, columns = len(board), len(board[0])
        result = []

        def recurse(node, row, column):
            if row < 0 or column < 0 or row >= rows or column >= columns:
                return

            char = board[row][column]
            if char not in node.map:
                return

            child = node.map[char]

            if child.word is not None:
                result.append(child.word)
                child.word = None

            board[row][column] = "#"
            recurse(child, row + 1, column)
            recurse(child, row - 1, column)
            recurse(child, row, column + 1)
            recurse(child, row, column - 1)
            board[row][column] = char

            if not child.map and child.word is None:
                del node.map[char]

        for row in range(rows):
            for column in range(columns):
                recurse(root, row, column)

        return result