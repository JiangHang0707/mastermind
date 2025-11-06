import random 
guesstaken = 0
numberscorrect = 0

print()
print("                        M A S T E R    M I N D                          ")
print("                            ---------------                             ")
print()
print("The rules to this Master Mind game is simple. You have to guess the 4 COLORS that I am thinking correctly.")
print()
print("                             R U L E S !          ")
print("                               ------             ")
print()
print(" 1. YOU only need to guess 4 colors. ")
print()
print(" 2. Please key in the correct keyword for each color. ( Without spaces )")
print("    E.g rbgy ")
print()
print(" 3. List of colors: Red (r), Blue (b), Green (g), Yellow (y). ")
print()
print("Let's begin!")

colorCode = ['r','b','g','y']
random.shuffle(colorCode)
print(colorCode)

print()
print()

playerGuess = str(input("Guess the color: "))
playerGuess = playerGuess.lower()
 
print ()

if list(playerGuess) == colorCode:
    print("You truly are a M A S T E R    M I N D . ")
else:
     
    counter = 0
 
    while list(playerGuess) != colorCode:
        if len(playerGuess) != 4:
            print("Invalid input! Please enter exactly 4 colors (e.g., rbgy).")
            playerGuess = input("Guess the color: ").lower()
            continue

        counter += 1
        count = 0
        correct = ['X'] * 4

        for p in range(4):  # Loop through the 4 positions
            if playerGuess[p] == colorCode[p]:
                count += 1
                correct[p] = playerGuess[p]

        if count < 4 and count != 0:
            print("Close! But you did get", count, "correct!")
            print("These are the correct guesses. Keep going!")
            print()
            for k in correct:
                print(k, end='')
            print()
            print()
            playerGuess = input("Guess the color: ").lower()

        elif count == 0:
            print("None of your guesses are correct!")
            playerGuess = input("Guess the color: ").lower()

    if list(playerGuess) == colorCode:
        print("You win!")
        print("It took you", counter, "tries")
 
print()   
print("Program ended")