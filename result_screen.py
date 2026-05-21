import tkinter as tk

from config import *

from utils import format_time


class ResultScreen:

    def __init__(self, root, result, seconds):

        self.root = root

        self.result = result

        self.seconds = seconds

        self.clear_screen()

        self.create_ui()

    # =========================
    # CLEAR
    # =========================
    def clear_screen(self):

        for widget in self.root.winfo_children():
            widget.destroy()

    # =========================
    # UI
    # =========================
    def create_ui(self):

        frame = tk.Frame(
            self.root,
            bg=BG_COLOR
        )

        frame.pack(expand=True)

        # title
        title = tk.Label(
            frame,
            text="KẾT QUẢ TRẬN ĐẤU",
            font=("Arial", 24, "bold"),
            bg=BG_COLOR
        )

        title.pack(pady=20)

        # result
        result_label = tk.Label(
            frame,
            text=self.result,
            font=("Arial", 22, "bold"),
            bg=BG_COLOR,
            fg="green"
        )

        result_label.pack(pady=10)

        # time
        time_label = tk.Label(
            frame,
            text=f"Thời gian: {format_time(self.seconds)}",
            font=FONT,
            bg=BG_COLOR
        )

        time_label.pack(pady=10)

        # replay
        replay_btn = tk.Button(
            frame,
            text="Đánh lại",
            font=FONT,
            width=20,
            command=self.play_again
        )

        replay_btn.pack(pady=15)

        # exit
        exit_btn = tk.Button(
            frame,
            text="Thoát",
            font=FONT,
            width=20,
            command=self.root.quit
        )

        exit_btn.pack(pady=10)

    # =========================
    # PLAY AGAIN
    # =========================
    def play_again(self):

        from menu_screen import MenuScreen

        MenuScreen(self.root)