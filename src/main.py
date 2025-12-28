import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Tic Tac Toe")
        self.root.geometry("550x500")
        
        self.currentPlayer = "X"
        self.buttons = []
        
        self.createBoard()
        self.root.mainloop()
    
    def createBoard(self):
        for row in range(3):
            buttonRow = []
            for col in range(3):
                btn = tk.Button(
                    self.root, 
                    text=" ", 
                    font=("Arial", 40), 
                    width=5, height=2,
                    command=lambda r=row, c=col: self.onClick(r, c)
                    )
                btn.grid(row=row, column=col)
                buttonRow.append(btn)
            self.buttons.append(buttonRow)
        
    def onClick(self, row, col):
        btn = self.buttons[row][col]
        if btn["text"] == " ":
            btn["text"] = self.currentPlayer
            
            if self.checkWinner():
                messagebox.showinfo("Game Over", f"Player {self.currentPlayer} wins!")
                self.resetGame()
            elif self.checkDraw():
                messagebox.showinfo("Game Over", "It's a draw!")
                self.resetGame()
            else:
                self.currentPlayer = "O" if self.currentPlayer == "X" else "X"
                if self.currentPlayer == "X":
                    btn.config(text="X",fg="blue")
                else:
                    btn.config(text="O",fg="red")
                
                
    def checkWinner(self):
        buttons = self.buttons
        # Check rows and columns
        for i in range(3):
            if buttons[i][0]["text"] == buttons[i][1]["text"] == buttons[i][2]["text"] != " ":
                return True
            if buttons[0][i]["text"] == buttons[1][i]["text"] == buttons[2][i]["text"] != " ":
                return True
        # Check diagonals
        if buttons[0][0]["text"] == buttons[1][1]["text"] == buttons[2][2]["text"] != " ":
            return True
        if buttons[0][2]["text"] == buttons[1][1]["text"] == buttons[2][0]["text"] != " ":
            return True
        return False
    
    def checkDraw(self):
        for row in range(3):
            for col in range(3):
                if self.buttons[row][col]["text"] == " ":
                    return False
        return True
    
    def resetGame(self):
        self.currentPlayer = "X"
        for row in range(3):
            for col in range(3):
                self.buttons[row][col]["text"] = " "
                self.buttons[row][col]["state"] = "normal"
        for row in self.buttons:
            for btn in row:
                btn.config(text=" ",state="normal")


if __name__ == "__main__":    TicTacToe()