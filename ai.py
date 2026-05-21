import math
import random

from config import *
from board import Board


class AI:

    def __init__(self, board, difficulty="medium"):

        self.board = board

        self.difficulty = difficulty

        self.max_depth = self.get_depth()

    # =========================
    # ĐỘ KHÓ
    # =========================
    def get_depth(self):

        if self.difficulty == "easy":
            return EASY_DEPTH

        elif self.difficulty == "hard":
            return HARD_DEPTH

        return MEDIUM_DEPTH

    # =========================
    # HÀM ĐÁNH GIÁ
    # =========================
    def evaluate(self):

        if self.board.check_win(PLAYER_O):
            return 100000

        if self.board.check_win(PLAYER_X):
            return -100000

        score = 0

        for row in range(self.board.rows):
            for col in range(self.board.cols):

                if self.board.board[row][col] == PLAYER_O:

                    score += self.evaluate_position(
                        row,
                        col,
                        PLAYER_O
                    )

                elif self.board.board[row][col] == PLAYER_X:

                    score -= self.evaluate_position(
                        row,
                        col,
                        PLAYER_X
                    )

        return score

    # =========================
    # ĐÁNH GIÁ VỊ TRÍ
    # =========================
    def evaluate_position(self, row, col, player):

        directions = [
            (0, 1),
            (1, 0),
            (1, 1),
            (-1, 1)
        ]

        total = 0

        for dr, dc in directions:

            count = 1

            for step in range(1, 5):

                nr = row + dr * step
                nc = col + dc * step

                if (
                    0 <= nr < self.board.rows and
                    0 <= nc < self.board.cols and
                    self.board.board[nr][nc] == player
                ):
                    count += 1
                else:
                    break

            total += count * count

        return total

    # =========================
    # MINIMAX
    # =========================
    def minimax(self, depth, alpha, beta, maximizing):

        score = self.evaluate()

        if (
            abs(score) >= 100000
            or
            depth == 0
            or
            self.board.is_full()
        ):
            return score

        moves = self.board.get_valid_moves()

        # MAX
        if maximizing:

            max_eval = -math.inf

            for row, col in moves:

                self.board.place_move(
                    row,
                    col,
                    PLAYER_O
                )

                eval_score = self.minimax(
                    depth - 1,
                    alpha,
                    beta,
                    False
                )

                self.board.remove_move(row, col)

                max_eval = max(
                    max_eval,
                    eval_score
                )

                alpha = max(
                    alpha,
                    eval_score
                )

                # alpha beta pruning
                if beta <= alpha:
                    break

            return max_eval

        # MIN
        else:

            min_eval = math.inf

            for row, col in moves:

                self.board.place_move(
                    row,
                    col,
                    PLAYER_X
                )

                eval_score = self.minimax(
                    depth - 1,
                    alpha,
                    beta,
                    True
                )

                self.board.remove_move(row, col)

                min_eval = min(
                    min_eval,
                    eval_score
                )

                beta = min(
                    beta,
                    eval_score
                )

                # alpha beta pruning
                if beta <= alpha:
                    break

            return min_eval

    # =========================
    # CHỌN NƯỚC ĐI TỐT NHẤT
    # =========================
    def best_move(self):

        best_score = -math.inf

        best_move = None

        moves = self.board.get_valid_moves()

        random.shuffle(moves)

        for row, col in moves:

            self.board.place_move(
                row,
                col,
                PLAYER_O
            )

            score = self.minimax(
                self.max_depth - 1,
                -math.inf,
                math.inf,
                False
            )

            self.board.remove_move(row, col)

            if score > best_score:

                best_score = score

                best_move = (row, col)

        return best_move