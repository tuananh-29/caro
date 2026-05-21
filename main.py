import tkinter as tk

from menu_screen import MenuScreen


def main():

    root = tk.Tk()

    root.title("Cờ Caro AI")

    root.geometry("1200x900")

    root.configure(bg="#F5F5F5")

    MenuScreen(root)

    root.mainloop()


if __name__ == "__main__":
    main()