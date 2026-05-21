import tkinter as tk
from tkinter import messagebox

from config import *
from board import Board
from ai import AI

from result_screen import ResultScreen

from utils import (
    format_time,
    switch_player
)


class GameScreen:

    def __init__(self, root, settings):

        self.root = root
        self.settings = settings

        self.clear_screen()

        self.rows = settings["rows"]
        self.cols = settings["cols"]

        self.mode = settings["mode"]

        self.board = Board(
            self.rows,
            self.cols
        )

        self.ai = None

        if self.mode == "PvE":

            self.ai = AI(
                self.board,
                settings["difficulty"]
            )

        # =========================
        # XÁC ĐỊNH NGƯỜI ĐI TRƯỚC
        # =========================

        if self.mode == "PvP":

            if settings["first_player"] == "player1":
                self.current_player = PLAYER_X
            else:
                self.current_player = PLAYER_O

        else:

            if settings["first_turn"] == "human":
                self.current_player = PLAYER_X
            else:
                self.current_player = PLAYER_O

        self.game_over = False
        self.paused = False

        self.move_history = []

        self.seconds = 0
        self.timer_job = None
        self.create_ui()

        self.update_status()

        self.update_timer()

        # AI đi trước
        if (
            self.mode == "PvE"
            and
            settings["first_turn"] == "ai"
        ):

            self.root.after(
                500,
                self.ai_move
            )

    # =========================
    # CLEAR UI
    # =========================
    def clear_screen(self):

        for widget in self.root.winfo_children():
            widget.destroy()

    # =========================
    # UI
    # =========================
    def create_ui(self):

        top_frame = tk.Frame(
            self.root,
            bg=BG_COLOR
        )

        top_frame.pack(pady=10)

        # timer
        self.timer_label = tk.Label(
            top_frame,
            text="Thời gian: 00:00",
            font=FONT,
            bg=BG_COLOR
        )

        self.timer_label.pack(
            side=tk.LEFT,
            padx=10
        )

        # pause
        self.pause_btn = tk.Button(
            top_frame,
            text="Dừng",
            command=self.toggle_pause
        )

        self.pause_btn.pack(
            side=tk.LEFT,
            padx=10
        )

        # undo
        undo_btn = tk.Button(
            top_frame,
            text="Undo",
            command=self.undo_move
        )

        undo_btn.pack(
            side=tk.LEFT,
            padx=10
        )

        # back
        back_btn = tk.Button(
            top_frame,
            text="Trở về",
            command=self.back_to_menu
        )

        back_btn.pack(
            side=tk.LEFT,
            padx=10
        )

        # trạng thái
        self.status_label = tk.Label(
            self.root,
            text="",
            font=FONT,
            bg=BG_COLOR
        )

        self.status_label.pack()

        # canvas
        self.canvas = tk.Canvas(
            self.root,
            width=self.cols * CELL_SIZE,
            height=self.rows * CELL_SIZE,
            bg="white"
        )

        self.canvas.pack(pady=10)

        self.draw_board()

        self.canvas.bind(
            "<Button-1>",
            self.handle_click
        )

    # =========================
    # UPDATE STATUS
    # =========================
    def update_status(self):

        if self.mode == "PvP":

            if self.current_player == PLAYER_X:
                text = f"Lượt: {self.settings['player1']} (X)"
            else:
                text = f"Lượt: {self.settings['player2']} (O)"

        else:

            if self.current_player == PLAYER_X:
                text = "Lượt: Người chơi (X)"
            else:
                text = "Lượt: Máy (O)"

        self.status_label.config(text=text)

    # =========================
    # DRAW BOARD
    # =========================
    def draw_board(self):

        for row in range(self.rows + 1):

            self.canvas.create_line(
                0,
                row * CELL_SIZE,
                self.cols * CELL_SIZE,
                row * CELL_SIZE,
                fill=LINE_COLOR
            )

        for col in range(self.cols + 1):

            self.canvas.create_line(
                col * CELL_SIZE,
                0,
                col * CELL_SIZE,
                self.rows * CELL_SIZE,
                fill=LINE_COLOR
            )

    # =========================
    # CLICK
    # =========================
    def handle_click(self, event):

        if self.game_over:
            return

        if self.paused:
            return

        # chặn click khi AI đang tới lượt
        if (
            self.mode == "PvE"
            and
            self.current_player == PLAYER_O
        ):
            return

        col = event.x // CELL_SIZE
        row = event.y // CELL_SIZE

        if (
            row >= self.rows
            or
            col >= self.cols
        ):
            return

        if not self.board.is_empty(row, col):
            return

        self.make_move(
            row,
            col,
            self.current_player
        )

        # AI đánh
        if (
            not self.game_over
            and
            not self.paused
            and
            self.mode == "PvE"
            and
            self.current_player == PLAYER_O
        ):

            self.root.after(
                200,
                self.ai_move
            )

    # =========================
    # MAKE MOVE
    # =========================
    def make_move(self, row, col, player):

        self.board.place_move(
            row,
            col,
            player
        )

        self.move_history.append(
            (row, col, player)
        )

        self.draw_piece(
            row,
            col,
            player
        )

        # thắng
        if self.board.check_win(player):

            self.game_over = True

            self.show_result(player)

            return

        # hòa
        if self.board.is_full():

            self.game_over = True

            self.show_draw()

            return

        # đổi lượt
        self.current_player = switch_player(
            self.current_player,
            PLAYER_X,
            PLAYER_O
        )

        self.update_status()

    # =========================
    # AI MOVE
    # =========================
    def ai_move(self):

        if self.game_over:
            return

        if self.paused:
            return

        move = self.ai.best_move()

        if move:

            row, col = move

            self.make_move(
                row,
                col,
                PLAYER_O
            )

    # =========================
    # DRAW PIECE
    # =========================
    def draw_piece(self, row, col, player):

        x1 = col * CELL_SIZE + 5
        y1 = row * CELL_SIZE + 5

        x2 = (col + 1) * CELL_SIZE - 5
        y2 = (row + 1) * CELL_SIZE - 5

        if player == PLAYER_X:

            self.canvas.create_line(
                x1,
                y1,
                x2,
                y2,
                fill=X_COLOR,
                width=2
            )

            self.canvas.create_line(
                x1,
                y2,
                x2,
                y1,
                fill=X_COLOR,
                width=2
            )

        else:

            self.canvas.create_oval(
                x1,
                y1,
                x2,
                y2,
                outline=O_COLOR,
                width=2
            )

    # =========================
    # TIMER
    # =========================
    def update_timer(self):

        if self.game_over:
            return

        if not self.paused:

            self.seconds += 1

            # kiểm tra widget còn tồn tại
            if self.timer_label.winfo_exists():

                self.timer_label.config(
                    text=f"Thời gian: {format_time(self.seconds)}"
                )

        # lưu ID after
        self.timer_job = self.root.after(
            TIMER_DELAY,
            self.update_timer
        )

    # =========================
    # PAUSE
    # =========================
    def toggle_pause(self):

        self.paused = not self.paused

        if self.paused:

            self.pause_btn.config(
                text="Tiếp tục"
            )

            self.status_label.config(
                text="Đã tạm dừng"
            )

        else:

            self.pause_btn.config(
                text="Dừng"
            )

            self.update_status()

    # =========================
    # UNDO
    # =========================
    def undo_move(self):

        if self.game_over:
            return

        if not self.move_history:
            return

        if self.mode == "PvE":

            for _ in range(2):

                if self.move_history:

                    row, col, player = (
                        self.move_history.pop()
                    )

                    self.board.remove_move(
                        row,
                        col
                    )

            self.current_player = PLAYER_X

        else:

            row, col, player = (
                self.move_history.pop()
            )

            self.board.remove_move(
                row,
                col
            )

            self.current_player = player

        self.redraw_board()

        self.update_status()

    # =========================
    # REDRAW
    # =========================
    def redraw_board(self):

        self.canvas.delete("all")

        self.draw_board()

        for row in range(self.rows):
            for col in range(self.cols):

                player = self.board.board[row][col]

                if player != EMPTY:

                    self.draw_piece(
                        row,
                        col,
                        player
                    )

    # =========================
    # RESULT
    # =========================
    def show_result(self, player):

        if self.mode == "PvP":

            if player == PLAYER_X:
                result = f"{self.settings['player1']} THẮNG"
            else:
                result = f"{self.settings['player2']} THẮNG"

        else:

            if player == PLAYER_X:
                result = "NGƯỜI CHƠI THẮNG"
            else:
                result = "MÁY THẮNG"

        ResultScreen(
            self.root,
            result,
            self.seconds
        )

    def show_draw(self):

        ResultScreen(
            self.root,
            "HÒA",
            self.seconds
        )

    # =========================
    # BACK
    # =========================
    def back_to_menu(self):

        if messagebox.askyesno(
            "Xác nhận",
            "Quay về menu?"
        ):

            # hủy timer
            if self.timer_job:
                self.root.after_cancel(self.timer_job)

            from menu_screen import MenuScreen

            MenuScreen(self.root)