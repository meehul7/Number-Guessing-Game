# Number Guessing Game
# The computer thinks of a number from 1 to 100 and I have 5 tries to find it.
# The player's name and score are saved in a text file after every game.

import random  # bring in the random tool to pick a random number


def play_game():  # one function that plays one full game and gives back the score
    # The computer picks a secret number
    secret_number = random.randint(1, 100)  # pick a random number from 1 to 100

    # For testing the number is always 42.
    # Remove this line to get a different number every time.
    secret_number = 42  # fix the number to 42 for testing

    tries_used = 0  # no tries used at the start

    # Keep asking until all 5 tries are used
    while tries_used < 5:  # repeat while tries are less than 5
        answer = input("Enter your guess (1-100): ")  # ask the player for a guess (text)

        # If it's not a whole number, ask again (no try is lost)
        if not answer.isdigit():  # check if the answer is not a whole number
            print("Invalid input. Enter a whole number.")  # show error message
            print("Attempts left:", 5 - tries_used)  # show tries left (no try lost)
            continue  # go back and ask again

        guess = int(answer)  # change the text into a number


        # If it's outside 1-100, ask again (no try is lost)
        if guess < 1 or guess > 100:  # check if the number is out of range
            print("Out of range. Enter a number between 1 and 100.")  # show error message
            print("Attempts left:", 5 - tries_used)  # show tries left (no try lost)
            continue  # go back and ask again


        # The guess is fine, so it counts as one try
        tries_used = tries_used + 1  # add 1 to tries used


        if guess == secret_number:  # check if the guess is correct
            if tries_used == 1:  # check if it was the first try
                print("Congratulations! You guessed it in 1 attempt.")  # win message (1 try)
            else:  # more than one try
                print("Congratulations! You guessed it in", tries_used, "attempts.")  # win message
            score = 6 - tries_used  # fewer tries = more points (1 try = 5, 5 tries = 1)
            return score  # stop the game and give back the score
        elif guess < secret_number:  # guess is smaller than the secret
            print("Too low! Attempts left:", 5 - tries_used)  # hint: go higher
        else:  # guess is bigger than the secret
            print("Too high! Attempts left:", 5 - tries_used)  # hint: go lower


    # We only reach here if the player never guessed it
    print("Game Over! The number was", secret_number)  # show the secret number
    print("Attempts used:", tries_used)  # show how many tries were used
    return 0  # the player lost, so the score is 0


def save_score(name, score):  # one function that saves the name and score in the file
    file = open("scores.txt", "a")  # open the file in add mode ("a" keeps old scores)
    file.write(name + " - " + str(score) + "\n")  # write one line like "Mehul - 5"
    file.close()  # close the file so the data is saved


# Ask the player's name once at the start
name = input("Enter your name: ").strip()  # ask for the name and remove extra spaces
while name == "":  # keep asking if the name is empty
    print("Name cannot be empty.")  # show error message
    name = input("Enter your name: ").strip()  # ask for the name again


# Start the game and ask if the player wants to go again
while True:  # keep running until we say stop
    score = play_game()  # play one game and get the score
    print("Your score:", score)  # show the score of this game
    save_score(name, score)  # save the name and score in scores.txt
    print("Score saved in scores.txt")  # tell the player the score is saved
    play_again = input("Play again? (y/n): ")  # ask if the player wants another game
    if play_again.lower() != "y":  # if the answer is not "y" (any case)
        print("Thanks for playing!")  # goodbye message
        break  # stop the program



