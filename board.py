from config import *


class Board:

    def __init__(self, rows, cols):

        self.rows = rows
        self.cols = cols

        # số quân cần để thắng
        self.win_length = min(5, rows, cols)

        self.board = [
            [EMPTY for _ in range(cols)]
            for _ in range(rows)
        ]

    # =========================
    # RESET BOARD
    # =========================
    def reset(self):

        self.board = [
            [EMPTY for _ in range(self.cols)]
            for _ in range(self.rows)
        ]

    # =========================
    # KIỂM TRA Ô TRỐNG
    # =========================
    def is_empty(self, row, col):

        return self.board[row][col] == EMPTY

    # =========================
    # ĐẶT QUÂN CỜ
    # =========================
    def place_move(self, row, col, player):

        self.board[row][col] = player

    # =========================
    # XÓA QUÂN CỜ
    # =========================
    def remove_move(self, row, col):

        self.board[row][col] = EMPTY

    # =========================
    # KIỂM TRA BÀN CỜ ĐẦY
    # =========================
    def is_full(self):

        for row in range(self.rows):
            for col in range(self.cols):

                if self.board[row][col] == EMPTY:
                    return False

        return True

    # =========================
    # KIỂM TRA THẮNG
    # =========================
    def check_win(self, player):

        directions = [
            (0, 1),
            (1, 0),
            (1, 1),
            (-1, 1)
        ]

        for row in range(self.rows):
            for col in range(self.cols):

                if self.board[row][col] != player:
                    continue

                for dr, dc in directions:

                    count = 1

                    for step in range(1, self.win_length):

                        nr = row + dr * step
                        nc = col + dc * step

                        if (
                            0 <= nr < self.rows and
                            0 <= nc < self.cols and
                            self.board[nr][nc] == player
                        ):
                            count += 1
                        else:
                            break

                    if count >= self.win_length:
                        return True

        return False

    # =========================
    # KIỂM TRA GAME OVER
    # =========================
    def game_over(self):

        return (
            self.check_win(PLAYER_X)
            or
            self.check_win(PLAYER_O)
            or
            self.is_full()
        )

    # =========================
    # LẤY NƯỚC ĐI HỢP LỆ
    # =========================
    def get_valid_moves(self):

        moves = []

        for row in range(self.rows):
            for col in range(self.cols):

                if self.board[row][col] == EMPTY:

                    if self.has_neighbor(row, col):
                        moves.append((row, col))

        # bàn cờ trống
        if not moves:

            return [
                (
                    self.rows // 2,
                    self.cols // 2
                )
            ]

        return moves

    # =========================
    # KIỂM TRA Ô LÂN CẬN
    # =========================
    def has_neighbor(self, row, col):

        for dr in range(-1, 2):
            for dc in range(-1, 2):

                nr = row + dr
                nc = col + dc

                if (
                    0 <= nr < self.rows and
                    0 <= nc < self.cols and
                    self.board[nr][nc] != EMPTY
                ):
                    return True

        return False