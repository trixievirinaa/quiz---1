import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic Tac Toe")
root.configure(bg="#0a1f44")  # dark blue
root.minsize(300, 380)

current = "X"
buttons = []

def check():
    wins = [(0,1,2),(3,4,5),(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),
            (0,4,8),(2,4,6)]
    
    for a,b,c in wins:
        if buttons[a]["text"] == buttons[b]["text"] == buttons[c]["text"] != "":
            messagebox.showinfo("Game Over", f"{buttons[a]['text']} Wins!")
            reset()
            return
    
    if all(b["text"] for b in buttons):
        messagebox.showinfo("Game Over", "Draw!")
        reset()

def click(i):
    global current
    if not buttons[i]["text"]:
        buttons[i]["text"] = current
        buttons[i]["fg"] = "#87c4ff" if current == "X" else "white"
        check()
        current = "O" if current == "X" else "X"
        status.config(text=f"Player {current}'s Turn")

def reset():
    global current
    current = "X"
    for b in buttons:
        b.config(text="")
    status.config(text="Player X's Turn")

# Title
tk.Label(root, text="TIC TAC TOE",
         font=("Arial",18,"bold"),
         bg="#0a1f44", fg="white").pack(pady=8)

# Status
status = tk.Label(root, text="Player X's Turn",
                  bg="#0a1f44", fg="white")
status.pack()

# Game Grid
frame = tk.Frame(root, bg="#0a1f44")
frame.pack(expand=True, fill="both", padx=10, pady=10)

for i in range(9):
    btn = tk.Button(frame, font=("Arial",24,"bold"),
                    bg="#000000", fg="black",
                    command=lambda i=i: click(i))
    btn.grid(row=i//3, column=i%3, sticky="nsew", padx=4, pady=4)
    buttons.append(btn)

for i in range(3):
    frame.grid_rowconfigure(i, weight=1)
    frame.grid_columnconfigure(i, weight=1)

tk.Button(root, text="Restart",
          bg="#87c4ff", fg="black",
          command=reset).pack(pady=8)

root.mainloop()