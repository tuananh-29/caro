import tkinter as tk
from tkinter import ttk

from config import *
from game_screen import GameScreen


class MenuScreen:

    def __init__(self, root):

        self.root = root

        self.clear_screen()

        self.create_ui()

    # =========================
    # XÓA GIAO DIỆN CŨ
    # =========================
    def clear_screen(self):

        for widget in self.root.winfo_children():
            widget.destroy()

    # =========================
    # GIAO DIỆN
    # =========================
    def create_ui(self):
        style = ttk.Style()

        style.configure(
            "Big.TCombobox",
            font=("Arial", 16),
            padding=8
        )

        self.root.option_add(
            "*TCombobox*Listbox.font",
            ("Arial", 16)
        )

        self.root.option_add(
            "*TCombobox*Font",
            ("Arial", 16)
        )
        
        title = tk.Label(
            self.root,
            text="GAME CỜ CARO AI",
            font=TITLE_FONT,
            bg=BG_COLOR
        )

        title.pack(pady=20)

        # =========================
        # KÍCH THƯỚC BÀN CỜ
        # =========================

        size_frame = tk.Frame(
            self.root,
            bg=BG_COLOR
        )

        size_frame.pack(pady=10)

        tk.Label(
            size_frame,
            text="Số hàng:",
            font=FONT,
            bg=BG_COLOR
        ).grid(row=0, column=0, padx=5)

        self.row_var = tk.IntVar(value=15)

        row_combo = ttk.Combobox(
            size_frame,
            textvariable=self.row_var,
            values=list(range(3, 16)),
            width=5,
            state="readonly",
            font=("Arial", 16),
            style="Big.TCombobox"
        )

        row_combo.grid(row=0, column=1)

        tk.Label(
            size_frame,
            text="Số cột:",
            font=FONT,
            bg=BG_COLOR
        ).grid(row=0, column=2, padx=5)

        self.col_var = tk.IntVar(value=15)

        col_combo = ttk.Combobox(
            size_frame,
            textvariable=self.col_var,
            values=list(range(3, 16)),
            width=5,
            state="readonly",
            font=("Arial", 16),
            style="Big.TCombobox"
        )

        col_combo.grid(row=0, column=3)

        # =========================
        # CHẾ ĐỘ CHƠI
        # =========================

        mode_frame = tk.Frame(
            self.root,
            bg=BG_COLOR
        )

        mode_frame.pack(pady=10)

        tk.Label(
            mode_frame,
            text="Chế độ:",
            font=FONT,
            bg=BG_COLOR
        ).pack(side=tk.LEFT)

        self.mode_var = tk.StringVar(value="PvE")

        tk.Radiobutton(
            mode_frame,
            text="PvP",
            variable=self.mode_var,
            value="PvP",
            command=self.update_mode_ui,
            bg=BG_COLOR,
            font=FONT
        ).pack(side=tk.LEFT)

        tk.Radiobutton(
            mode_frame,
            text="PvE",
            variable=self.mode_var,
            value="PvE",
            command=self.update_mode_ui,
            bg=BG_COLOR,
            font=FONT
        ).pack(side=tk.LEFT)

        # =========================
        # FRAME TÙY CHỌN
        # =========================

        self.option_frame = tk.Frame(
            self.root,
            bg=BG_COLOR
        )

        self.option_frame.pack(pady=10)

        self.update_mode_ui()

        # =========================
        # NÚT BẮT ĐẦU
        # =========================

        start_btn = tk.Button(
            self.root,
            text="Bắt đầu",
            font=FONT,
            width=20,
            command=self.start_game
        )

        start_btn.pack(pady=20)

    # =========================
    # CẬP NHẬT UI
    # =========================
    def update_mode_ui(self):

        for widget in self.option_frame.winfo_children():
            widget.destroy()

        mode = self.mode_var.get()

        # =========================
        # PvP
        # =========================

        if mode == "PvP":

            tk.Label(
                self.option_frame,
                text="Tên người chơi 1:",
                bg=BG_COLOR,
                font=FONT
            ).grid(row=0, column=0, pady=5)

            self.player1_entry = tk.Entry(
                self.option_frame,
                font=("Arial", 16)
            )

            self.player1_entry.grid(row=0, column=1)

            tk.Label(
                self.option_frame,
                text="Tên người chơi 2:",
                bg=BG_COLOR,
                font=FONT
            ).grid(row=1, column=0, pady=5)

            self.player2_entry = tk.Entry(
                self.option_frame,
                font=("Arial", 16)
            )

            self.player2_entry.grid(row=1, column=1)

            tk.Label(
                self.option_frame,
                text="Người đi trước:",
                bg=BG_COLOR,
                font=FONT
            ).grid(row=2, column=0)

            self.first_player_var = tk.StringVar(
                value="player1"
            )

            ttk.Combobox(
                self.option_frame,
                textvariable=self.first_player_var,
                style="Big.TCombobox",
                font=("Arial", 16),
                values=[
                    "player1",
                    "player2"
                ],
                state="readonly"
            ).grid(row=2, column=1)

        # =========================
        # PvE
        # =========================

        else:

            tk.Label(
                self.option_frame,
                text="Độ khó:",
                bg=BG_COLOR,
                font=FONT
            ).grid(row=0, column=0, pady=5)

            self.difficulty_var = tk.StringVar(
                value="medium"
            )

            ttk.Combobox(
                self.option_frame,
                textvariable=self.difficulty_var,
                values=[
                    "easy",
                    "medium",
                    "hard"
                ],
                state="readonly",
                style="Big.TCombobox"
            ).grid(row=0, column=1)

            tk.Label(
                self.option_frame,
                text="Ai đi trước:",
                bg=BG_COLOR,
                font=FONT
            ).grid(row=1, column=0)

            self.first_turn_var = tk.StringVar(
                value="human"
            )

            ttk.Combobox(
                self.option_frame,
                textvariable=self.first_turn_var,
                values=[
                    "human",
                    "ai"
                ],
                state="readonly",
                style="Big.TCombobox"
            ).grid(row=1, column=1)

    # =========================
    # BẮT ĐẦU GAME
    # =========================
    def start_game(self):

        settings = {

            "rows": self.row_var.get(),
            "cols": self.col_var.get(),
            "mode": self.mode_var.get()

        }

        # PvP
        if settings["mode"] == "PvP":

            player1 = self.player1_entry.get().strip()
            player2 = self.player2_entry.get().strip()

            if player1 == "":
                player1 = "Người chơi thứ nhất"

            if player2 == "":
                player2 = "Người chơi thứ hai"

            settings["player1"] = player1
            settings["player2"] = player2

            settings["first_player"] = (
                self.first_player_var.get()
            )

        # PvE
        else:

            settings["difficulty"] = (
                self.difficulty_var.get()
            )

            settings["first_turn"] = (
                self.first_turn_var.get()
            )

        GameScreen(
            self.root,
            settings
        )