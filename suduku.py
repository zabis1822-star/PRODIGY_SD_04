import tkinter as tk
from tkinter import messagebox



def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return i, j
    return None


def is_valid(board, num, pos):
    row, col = pos

    for j in range(9):
        if board[row][j] == num:
            return False

        for i in range(9):
            if board[i][col] == num:
                return False

    box_x = col // 3
    box_y = row // 3

    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num:
                return False

    return True


def solve(board):
    find = find_empty(board)
    if not find:
        return True

    row, col = find

    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num

            if solve(board):
                return True

            board[row][col] = 0

    return False


root = tk.Tk()
root.title("Sudoku Solver")

entries = []


for i in range(9):
    row = []
    for j in range(9):
        e = tk.Entry(root, width=3, font=("Arial", 18), justify="center")
        e.grid(row=i, column=j, padx=2, pady=2)
        row.append(e)
    entries.append(row)


def get_board():
    board = []
    for i in range(9):
        row = []
        for j in range(9):
            val = entries[i][j].get()
            if val == "":
                row.append(0)
            else:
                try:
                    num = int(val)
                    if num < 1 or num > 9:
                        raise ValueError
                    row.append(num)
                except:
                    messagebox.showerror("Error", "Enter numbers 1-9 only")
                    return None
        board.append(row)
    return board


def update_board(board):
    for i in range(9):
        for j in range(9):
            entries[i][j].delete(0, tk.END)
            entries[i][j].insert(0, str(board[i][j]))


def solve_sudoku():
    board = get_board()
    if board:
        if solve(board):
            update_board(board)
        else:
            messagebox.showinfo("Result", "No solution exists")


def clear_board():
    for i in range(9):
        for j in range(9):
            entries[i][j].delete(0, tk.END)


solve_btn = tk.Button(root, text="Solve", command=solve_sudoku, bg="green", fg="white")
solve_btn.grid(row=10, column=2, columnspan=2, pady=10)

clear_btn = tk.Button(root, text="Clear", command=clear_board, bg="red", fg="white")
clear_btn.grid(row=10, column=5, columnspan=2, pady=10)

root.mainloop()
