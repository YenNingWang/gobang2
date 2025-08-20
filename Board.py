# Board.py
# 五子棋棋盤邏輯與規則

class Board:
    def __init__(self, width, height, n_in_row):
        """
        初始化棋盤
        :param width: 棋盤寬度
        :param height: 棋盤高度
        :param n_in_row: 幾子連線獲勝
        """
        self.width = width
        self.height = height
        self.n_in_row = n_in_row
        # 棋盤用 0 表示空格，1 表示玩家1，-1 表示玩家2
        self.board = [[0] * width for _ in range(height)]
        self.history = []  # 紀錄下過的步驟

    def place_piece(self, x, y, player):
        """在 (x, y) 位置為指定玩家落子"""
        if self.board[x][y] == 0:
            self.board[x][y] = player
            self.history.append((x, y, player))
        else:
            raise ValueError("Illegal move: spot already taken.")

    def check_win(self, player):
        """判斷指定玩家是否獲勝（橫、縱、斜線）"""
        for x in range(self.width):
            for y in range(self.height):
                if self.board[x][y] == player:
                    if self.check_line(x, y, 1, 0, player) or \
                       self.check_line(x, y, 0, 1, player) or \
                       self.check_line(x, y, 1, 1, player) or \
                       self.check_line(x, y, 1, -1, player):
                        return True
        return False

    def check_line(self, x, y, dx, dy, player):
        """檢查從 (x, y) 往 (dx, dy) 方向是否 n_in_row 連線"""
        count = 0
        for i in range(self.n_in_row):
            nx, ny = x + i * dx, y + i * dy
            if 0 <= nx < self.width and 0 <= ny < self.height and self.board[nx][ny] == player:
                count += 1
            else:
                break
        return count == self.n_in_row

    def is_full(self):
        """判斷棋盤是否已滿（平局）"""
        return all(self.board[x][y] != 0 for x in range(self.width) for y in range(self.height))

    def get_empty_positions(self):
        """取得所有可落子的空位"""
        return [(x, y) for x in range(self.width) for y in range(self.height) if self.board[x][y] == 0]

    def render(self):
        """文字顯示棋盤"""
        for row in self.board:
            print(" ".join(str(cell) for cell in row))