import tkinter as tk
from tkinter import messagebox
import random

# -------------------------------
# GAME CONFIGURATION
# -------------------------------
BOARD_SIZE = 10
CELL_SIZE = 60
WINDOW_WIDTH = BOARD_SIZE * CELL_SIZE
WINDOW_HEIGHT = BOARD_SIZE * CELL_SIZE

snakes = {
    99: 54,
    95: 72,
    92: 70,
    83: 57,
    69: 33,
    64: 36,
    59: 17,
    48: 9
}

ladders = {
    4: 25,
    13: 46,
    27: 56,
    33: 49,
    42: 63,
    50: 69,
    62: 81,
    74: 92
}

player_positions = {
    "Player 1": 0,
    "Player 2": 0
}

current_player = "Player 1"

# -------------------------------
# MAIN WINDOW
# -------------------------------
root = tk.Tk()
root.title("Snake and Ladder Game")
root.geometry("950x700")
root.config(bg="white")

# -------------------------------
# MAIN FRAME
# -------------------------------
main_frame = tk.Frame(root, bg="white")
main_frame.pack(fill="both", expand=True, padx=20, pady=20)

# -------------------------------
# LEFT SIDE - BOARD
# -------------------------------
board_frame = tk.Frame(main_frame, bg="white")
board_frame.pack(side="left", padx=10)

title_label = tk.Label(
    board_frame,
    text="🐍 Snake and Ladder Game 🪜",
    font=("Arial", 20, "bold"),
    bg="white",
    fg="darkblue"
)
title_label.pack(pady=10)

canvas = tk.Canvas(board_frame, width=WINDOW_WIDTH, height=WINDOW_HEIGHT, bg="white", highlightthickness=2)
canvas.pack()

# -------------------------------
# RIGHT SIDE - INFO PANEL
# -------------------------------
info_frame = tk.Frame(main_frame, bg="#f5f5f5", bd=2, relief="ridge", width=250)
info_frame.pack(side="right", fill="y", padx=20, ipadx=10, ipady=10)

info_title = tk.Label(
    info_frame,
    text="🎮 Game Info",
    font=("Arial", 18, "bold"),
    bg="#f5f5f5",
    fg="darkgreen"
)
info_title.pack(pady=15)

turn_label = tk.Label(
    info_frame,
    text=f"Turn: {current_player}",
    font=("Arial", 14, "bold"),
    bg="#f5f5f5",
    fg="blue"
)
turn_label.pack(pady=10)

dice_label = tk.Label(
    info_frame,
    text="Dice: -",
    font=("Arial", 14),
    bg="#f5f5f5"
)
dice_label.pack(pady=10)

p1_label = tk.Label(
    info_frame,
    text="Player 1 Position: 0",
    font=("Arial", 13),
    bg="#f5f5f5",
    fg="purple"
)
p1_label.pack(pady=10)

p2_label = tk.Label(
    info_frame,
    text="Player 2 Position: 0",
    font=("Arial", 13),
    bg="#f5f5f5",
    fg="brown"
)
p2_label.pack(pady=10)

status_label = tk.Label(
    info_frame,
    text="Status: Start the Game!",
    font=("Arial", 12, "italic"),
    bg="#f5f5f5",
    fg="black",
    wraplength=220,
    justify="center"
)
status_label.pack(pady=20)

# -------------------------------
# BOARD STORAGE
# -------------------------------
box_centers = {}

# -------------------------------
# DRAW BOARD
# -------------------------------
def draw_board():
    colors = ["#f4a261", "#e9c46a"]

    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            actual_row = BOARD_SIZE - 1 - row

            if actual_row % 2 == 0:
                number = actual_row * 10 + col + 1
            else:
                number = actual_row * 10 + (10 - col)

            x1 = col * CELL_SIZE
            y1 = row * CELL_SIZE
            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE

            color = colors[(row + col) % 2]

            canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="white", width=2)
            canvas.create_text(x1 + 15, y1 + 15, text=str(number), font=("Arial", 10, "bold"))

            box_centers[number] = ((x1 + x2) // 2, (y1 + y2) // 2)

# -------------------------------
# DRAW SNAKES
# -------------------------------
def draw_snakes():
    for head, tail in snakes.items():
        x1, y1 = box_centers[head]
        x2, y2 = box_centers[tail]

        canvas.create_line(x1, y1, x2, y2, fill="red", width=5, smooth=True)
        canvas.create_text(x1, y1, text="🐍", font=("Arial", 16))

# -------------------------------
# DRAW LADDERS
# -------------------------------
def draw_ladders():
    for start, end in ladders.items():
        x1, y1 = box_centers[start]
        x2, y2 = box_centers[end]

        canvas.create_line(x1 - 8, y1, x2 - 8, y2, fill="green", width=4)
        canvas.create_line(x1 + 8, y1, x2 + 8, y2, fill="green", width=4)

        for i in range(1, 6):
            sx = x1 - 8 + (x2 - x1) * i / 6
            sy = y1 + (y2 - y1) * i / 6
            ex = x1 + 8 + (x2 - x1) * i / 6
            ey = y1 + (y2 - y1) * i / 6
            canvas.create_line(sx, sy, ex, ey, fill="green", width=2)

# -------------------------------
# DRAW PLAYERS
# -------------------------------
def draw_players():
    canvas.delete("player")

    p1 = player_positions["Player 1"]
    p2 = player_positions["Player 2"]

    if p1 > 0:
        x, y = box_centers[p1]
        canvas.create_oval(x - 18, y - 18, x - 2, y - 2, fill="blue", tags="player")
        canvas.create_text(x - 10, y - 10, text="1", fill="white", font=("Arial", 10, "bold"), tags="player")

    if p2 > 0:
        x, y = box_centers[p2]
        canvas.create_oval(x + 2, y + 2, x + 18, y + 18, fill="purple", tags="player")
        canvas.create_text(x + 10, y + 10, text="2", fill="white", font=("Arial", 10, "bold"), tags="player")

# -------------------------------
# UPDATE INFO PANEL
# -------------------------------
def update_info():
    turn_label.config(text=f"Turn: {current_player}")
    p1_label.config(text=f"Player 1 Position: {player_positions['Player 1']}")
    p2_label.config(text=f"Player 2 Position: {player_positions['Player 2']}")

# -------------------------------
# GAME LOGIC
# -------------------------------
def roll_dice():
    global current_player

    dice = random.randint(1, 6)
    dice_label.config(text=f"Dice: {dice}")

    current_pos = player_positions[current_player]
    new_pos = current_pos + dice
    status_text = f"{current_player} moved to {new_pos}"

    if new_pos <= 100:
        player_positions[current_player] = new_pos

        if new_pos in snakes:
            player_positions[current_player] = snakes[new_pos]
            status_text = f"🐍 {current_player} bitten by snake!\nMoved to {snakes[new_pos]}"

        elif new_pos in ladders:
            player_positions[current_player] = ladders[new_pos]
            status_text = f"🪜 {current_player} climbed ladder!\nMoved to {ladders[new_pos]}"

    status_label.config(text=f"Status: {status_text}")
    draw_players()
    update_info()

    if player_positions[current_player] == 100:
        messagebox.showinfo("Winner", f"🎉 {current_player} wins the game!")
        reset_game()
        return

    current_player = "Player 2" if current_player == "Player 1" else "Player 1"
    update_info()

# -------------------------------
# RESET GAME
# -------------------------------
def reset_game():
    global current_player
    player_positions["Player 1"] = 0
    player_positions["Player 2"] = 0
    current_player = "Player 1"
    dice_label.config(text="Dice: -")
    status_label.config(text="Status: Start the Game!")
    update_info()
    draw_players()

# -------------------------------
# BUTTONS
# -------------------------------
roll_button = tk.Button(
    info_frame,
    text="🎲 Roll Dice",
    font=("Arial", 14, "bold"),
    bg="green",
    fg="white",
    width=15,
    command=roll_dice
)
roll_button.pack(pady=15)

reset_button = tk.Button(
    info_frame,
    text="🔄 Reset Game",
    font=("Arial", 14, "bold"),
    bg="orange",
    fg="white",
    width=15,
    command=reset_game
)
reset_button.pack(pady=10)

# -------------------------------
# INITIAL DRAW
# -------------------------------
draw_board()
draw_snakes()
draw_ladders()
draw_players()
update_info()

# -------------------------------
# RUN
# -------------------------------
root.mainloop()