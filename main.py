def main():
    import tkinter as tk
    global currentPlayer
    currentPlayer = "X"  
    buttons = []
    
    def checkWinner():
        # Checking XXX or OOO in rows and columns
        for row in range(3):
            if buttons[row][0]["text"] == buttons[row][1]["text"] == buttons[row][2]["text"] != " ":
                return True
        for col in range(3):
            if buttons[0][col]["text"] == buttons[1][col]["text"] == buttons[2][col]["text"] != " ":
                return True
        if buttons[0][0]["text"] == buttons[1][1]["text"] == buttons[2][2]["text"] != " ":
            return True
        if buttons[0][2]["text"] == buttons[1][1]["text"] == buttons[2][0]["text"] != " ":
            return True
        return False

    def checkDraw():
        for row in range(3):
            for col in range(3):
                if buttons[row][col]["text"] == " ":
                    return False
        return True
    
    def resetGame():
        global currentPlayer
        currentPlayer = "X"
        for row in range(3):
            for col in range(3):
                buttons[row][col]["text"] = " "
                buttons[row][col]["state"] = "normal"

    def onClick(row, col):
        global currentPlayer
       
        btn = buttons[row][col]
        print(f"Clicked Cell: {row}, {col}")
        
        if btn["text"] == " ":
            btn["text"] = currentPlayer
            
            if checkWinner():
                print(f"Player {currentPlayer} wins!")
                for r in range(3):
                    for c in range(3):
                        buttons[r][c]["state"] = "disabled"
                resetGame()
                return
            elif checkDraw():
                print("It's a draw!")
                resetGame()
                return
            
            currentPlayer = "O" if currentPlayer == "X" else "X"

    root = tk.Tk()          # Create window
    root.title("Tic Tac Toe")
    root.geometry("500x500")
    
  
    for row in range(3):
        rowButtons = []
        for col in range(3):
            btn = tk.Button(
                root,
                text=" ",
                font=("Arial", 60),
                width=3,
                height=1,
                command=lambda r=row, c=col: onClick(r, c)
            )
            btn.grid(row=row, column=col)
            rowButtons.append(btn)
        buttons.append(rowButtons)

    root.mainloop()         # Start event loop


def gameStart():
    print("Starting the game...")


if __name__ == "__main__":
    main()
