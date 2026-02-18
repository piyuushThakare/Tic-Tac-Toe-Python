



# ----- THEME COLORS -----
BG_COLOR = "#0b0f1a"      # Dark blue-black
BTN_COLOR = "#00e5ff"     # Neon cyan
TEXT_COLOR = "#ffffff"   # White
GRID_COLOR = "#1f2a44"    # Dark grid
WIN_COLOR = "#00ff99"     # Neon green





from tkinter import *
window = Tk()
window.configure(bg=BG_COLOR)
window.title("Tic Tac Toe")
window.geometry("400x500")
window.resizable(False, False)



board = [" "] * 9
player1 = ""
player2 = ""
current_player = ""
game_running = True
buttons = []


player1_name = ""
player2_name = ""

def clear_window():
    for widget in window.winfo_children():
        widget.destroy()


def welcome_screen():
    clear_window()
    window.configure(bg=BG_COLOR)

    Label(
        window,
        text="TIC TAC TOE",
        font=("Arial", 28, "bold"),
        fg=BTN_COLOR,
        bg=BG_COLOR
    ).pack(pady=60)

    Label(
        window,
        text="X  vs  O",
        font=("Arial", 16),
        fg=TEXT_COLOR,
        bg=BG_COLOR
    ).pack(pady=10)

    Button(
        window,
        text="START GAME",
        font=("Arial", 14, "bold"),
        bg=BTN_COLOR,
        fg="black",
        width=15,
        activebackground=WIN_COLOR,
        command=player_name_screen
    ).pack(pady=40)




def player_name_screen():
    clear_window()
    window.configure(bg=BG_COLOR)

    Label(
        window,
        text="Enter Player Names",
        font=("Arial", 20, "bold"),
        fg=TEXT_COLOR,
        bg=BG_COLOR
    ).pack(pady=30)

    Label(window, text="Player 1 Name:", fg=TEXT_COLOR, bg=BG_COLOR).pack()
    p1_entry = Entry(window, font=("Arial", 14))
    p1_entry.pack(pady=5)

    Label(window, text="Player 2 Name:", fg=TEXT_COLOR, bg=BG_COLOR).pack()
    p2_entry = Entry(window, font=("Arial", 14))
    p2_entry.pack(pady=5)

    def save_names():
        global player1_name, player2_name
        player1_name = p1_entry.get()
        player2_name = p2_entry.get()

        if player1_name == "":
            player1_name = "Player 1"
        if player2_name == "":
            player2_name = "Player 2"

        player_selection_screen()

    Button(
        window,
        text="CONTINUE",
        font=("Arial", 12, "bold"),
        bg=BTN_COLOR,
        fg="black",
        command=save_names
    ).pack(pady=30)


def choose_symbol(symbol):
    global player1, player2, current_player
    player1 = symbol
    player2 = "O" if symbol == "X" else "X"
    current_player = player1
    reset_game()
    game_screen()



def player_selection_screen():
    clear_window()
    window.configure(bg=BG_COLOR)

    Label(
        window,
        text="Choose Your Symbol",
        font=("Arial", 20, "bold"),
        fg=TEXT_COLOR,
        bg=BG_COLOR
    ).pack(pady=40)

    Button(
        window,
        text="X",
        font=("Arial", 24, "bold"),
        bg=BTN_COLOR,
        fg="black",
        width=5,
        command=lambda: choose_symbol("X")
    ).pack(pady=10)

    Button(
        window,
        text="O",
        font=("Arial", 24, "bold"),
        bg=BTN_COLOR,
        fg="black",
        width=5,
        command=lambda: choose_symbol("O")
    ).pack(pady=10)



def game_screen():
    clear_window()
    window.configure(bg=BG_COLOR)
    buttons.clear()

    name = player1_name if current_player == player1 else player2_name

    Label(
    window,
    text=f"Turn: {name} ({current_player})",
    font=("Arial", 14, "bold"),
    fg=WIN_COLOR,
    bg=BG_COLOR
).grid(row=0, column=0, columnspan=3, pady=20)

    for i in range(9):
        btn = Button(
            window,
            text=board[i],
            font=("Arial", 24, "bold"),
            width=5,
            height=2,
            bg=GRID_COLOR,
            fg=BTN_COLOR,
            activebackground=BTN_COLOR,
            activeforeground="black",
            command=lambda i=i: on_button_click(i)
        )
        btn.grid(row=(i // 3) + 1, column=i % 3, padx=5, pady=5)
        buttons.append(btn)



def on_button_click(index):
    global game_running, current_player

    if board[index] == " " and game_running:
        board[index] = current_player
        buttons[index]["text"] = current_player

        if check_winner():
            winner_name = player1_name if current_player == player1 else player2_name
            result_popup(f"{winner_name} WINS!")

            game_running = False
            return

        if check_draw():
            result_popup("It's a Draw!")
            game_running = False
            return

        switch_player()
        game_screen()



def result_popup(message):
    popup = Toplevel(window)
    popup.title("Game Over")
    popup.geometry("260x160")
    popup.configure(bg=BG_COLOR)

    Label(
        popup,
        text=message,
        font=("Arial", 16, "bold"),
        fg=WIN_COLOR,
        bg=BG_COLOR
    ).pack(pady=25)

    Button(
        popup,
        text="PLAY AGAIN",
        font=("Arial", 12, "bold"),
        bg=BTN_COLOR,
        fg="black",
        width=12,
        command=lambda: [popup.destroy(), player_selection_screen()]
    ).pack(pady=10)



def check_winner():
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    for a,b,c in wins:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return True
    return False

def check_draw():
    return " " not in board

def switch_player():
    global current_player
    current_player = player2 if current_player == player1 else player1

def reset_game():
    global board, game_running
    board = [" "] * 9
    game_running = True



welcome_screen()
window.mainloop()



# buttons = []


# def welcome_screen():
#     clear_window()

#     title = Label(window, text="TIC TAC TOE", font=("Arial", 24, "bold"))
#     title.pack(pady=40)

#     subtitle = Label(window, text="X  vs  O", font=("Arial", 14))
#     subtitle.pack(pady=10)

#     start_btn = Button(
#         window,
#         text="START GAME",
#         font=("Arial", 14),
#         width=15,
#         command=player_selection_screen
#     )
#     start_btn.pack(pady=40)


# def clear_window():
#     for widget in window.winfo_children():
#         widget.destroy()

# def choose_symbol(symbol):
#     global player1, player2
#     player1 = symbol
#     player2 = "O" if symbol == "X" else "X"
#     reset_game()
#     game_screen()

# def player_selection_screen():
#     clear_window()

#     label = Label(window, text="Choose Your Symbol", font=("Arial", 18))
#     label.pack(pady=30)

#     btn_x = Button(
#         window, text="X",
#         font=("Arial", 20),
#         width=5,
#         command=lambda: choose_symbol("X")
#     )
#     btn_x.pack(pady=10)

#     btn_o = Button(
#         window, text="O",
#         font=("Arial", 20),
#         width=5,
#         command=lambda: choose_symbol("O")
#     )
#     btn_o.pack(pady=10)


# def game_screen():
#     clear_window()

#     info = Label(
#         window,
#         text=f"Player {current_player}'s Turn",
#         font=("Arial", 14)
#     )
#     info.grid(row=0, column=0, columnspan=3, pady=20)

#     buttons.clear()

#     for i in range(9):
#         btn = Button(
#             window,
#             text=" ",
#             font=("Arial", 20),
#             width=5,
#             height=2,
#             command=lambda i=i: on_button_click(i)
#         )
#         btn.grid(row=(i//3)+1, column=i%3)
#         buttons.append(btn)


# def result_popup(message):
#     popup = Toplevel()
#     popup.title("Game Over")
#     popup.geometry("250x150")

#     msg = Label(popup, text=message, font=("Arial", 14))
#     msg.pack(pady=20)

#     replay = Button(
#         popup,
#         text="Play Again",
#         command=lambda: [popup.destroy(), player_selection_screen()]
#     )
#     replay.pack()



# #-----------------------------------------------------------------------------------------------------------------------------
# # def clear_screen():
# #     print("\n" * 50)

# # def splash_screen():
# #     clear_screen()
# #     print("################################")
# #     print("#                              #")
# #     print("#        TIC TAC TOE            #")
# #     print("#           X  vs  O            #")
# #     print("#                              #")
# #     print("################################")
# #     print()
# #     input("Press ENTER to start the game...")


# # def select_player_symbol():
# #     global player1, player2
# #     clear_screen()
# #     print("====== PLAYER SELECTION ======")
# #     print()
# #     choice = input("Player 1, choose X or O: ").upper()

# #     while choice not in ["X", "O"]:
# #         choice = input("Invalid choice! Choose X or O: ").upper()

# #     player1 = choice
# #     player2 = "O" if player1 == "X" else "X"

# #     print()
# #     print("Player 1 is:", player1)
# #     print("Player 2 is:", player2)
# #     input("\nPress ENTER to continue...")

# #====================================================================================================================================

# # Tic Tac Toe Backend Logic

# board = [" ", " ", " ",
#          " ", " ", " ",
#          " ", " ", " "]

# player1 = "X"
# player2 = "O"
# current_player = player1
# game_running = True

# #---------------------------------------------------------------------------------------------------------------------------------
# # Display the current state of the board of the game 
# # def show_board():
# #     clear_screen()
# #     print("====== TIC TAC TOE ======")
# #     print()
# #     print(f" Player 1 ({player1})  vs  Player 2 ({player2})")
# #     print()
# #     print("   1   |   2   |   3   ")
# #     print("  ", board[0], " | ", board[1], " | ", board[2])
# #     print("-------|-------|-------")
# #     print("   4   |   5   |   6   ")
# #     print("  ", board[3], " | ", board[4], " | ", board[5])
# #     print("-------|-------|-------")
# #     print("   7   |   8   |   9   ")
# #     print("  ", board[6], " | ", board[7], " | ", board[8])
# #     print()
# #     print("Turn:", current_player)


# #=================================================================================================================================

# # handles player moves like x shoud be and which place and o should be at which place of the game 
# def player_move():
#     position = int(input(f"Player {current_player}, choose position (1-9): ")) - 1

#     if board[position] == " ":
#         board[position] = current_player
#     else:
#         print("❌ Position already taken. Try again.")
#         player_move()


# #winner logic of the game
# def check_winner():
#     winning_combinations = [
#         (0,1,2), (3,4,5), (6,7,8),
#         (0,3,6), (1,4,7), (2,5,8),
#         (0,4,8), (2,4,6)
#     ]

#     for a, b, c in winning_combinations:
#         if board[a] == board[b] == board[c] and board[a] != " ":
#             return True
#     return False



# #Draw game result logic
# def check_draw():
#     if " " not in board:
#         return True
#     return False

# def result_screen(message):
#     print()
#     print("############################")
#     print("#                          #")
#     print(f"#   {message.center(20)}   #")
#     print("#                          #")
#     print("############################")
#     print()



# #player switch logic
# def switch_player():
#     global current_player
#     if current_player == player1:
#         current_player = player2
#     else:
#         current_player = player1



# #----------------------------------------------------------------------------------------------------------------------------------------
# # def start_game():
# #     global game_running
# #     splash_screen()
# #     select_player_symbol()
# #     reset_game()

# #     while game_running:
# #         show_board()
# #         player_move()

# #         if check_winner():
# #             show_board()
# #             result_screen(f"PLAYER {current_player} WINS!")
# #             break

# #         if check_draw():
# #             show_board()
# #             result_screen("IT'S A DRAW!")
# #             break

# #         switch_player()

# #========================================================================================================================================================

# def reset_game():
#     global board, current_player, game_running
#     board = [" "] * 9
#     current_player = player1
#     game_running = True

# start_game()

# #end of the game logics. 
# welcome_screen()
# window.mainloop()
