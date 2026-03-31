import random

def random_word(word_list):  # Function to choose a random word from the list
    return random.choice(word_list)

# Read word list from file
words_file = r"/Users/samanthascott/Downloads/words (1).txt"
with open(words_file, "r") as file:
    content = file.read()
    word_list = content.strip().lower().split()

# Loop so player can play again 
while True:
    secret_word = random_word(word_list) #use the randm_word function to get word from the list
    letters_guessed = []                #Making an empty list with letters_guessed
    mistakes_made = 0                   #Iinitally 0 
    max_guesses = 6                     #Starts user off with 6 lives
    
    def current_play(secret_word, letters_guessed):     #defining the function that shows the display of the current play
        display = ""
        for letter in secret_word:
            if letter in letters_guessed:
                display += letter
            else:
                display += "_"
        return display

    def letters_already_guessed(secret_word, letters_guessed):          #function to create list of incorrect letters 
        incorrect_guesses = [letter for letter in letters_guessed if letter not in secret_word]
        correct_guesses = [letter for letter in letters_guessed if letter in secret_word]
        print("Letters guessed right:", correct_guesses)
        print("Letters guessed wrong:", incorrect_guesses)

    def is_word_guessed(secret_word, letters_guessed):                  #function to check if the game is over
        for letter in secret_word:
            if letter not in letters_guessed:
                return False
        return True

    print("\nWelcome to Sam's Hangman! Let's go!")
    print(f"Hint!The word is {len(secret_word)} characters long.")

    # Game round
    while mistakes_made < max_guesses and not is_word_guessed(secret_word, letters_guessed):
        print("\nThe word is:", current_play(secret_word, letters_guessed))
        print(f"You have {max_guesses - mistakes_made} lives left.")
        letters_already_guessed(secret_word, letters_guessed) #clling the letters already gussed function to display correct and incorrect lists

        guess = input("Guess a letter: ").lower() #Get's user input and ensure it's lowercsse

        if not guess.isalpha() or len(guess) != 1: #if sttement that makes sure the input is one single character 
            print("Invalid input. Please input a single letter.")
            continue

        if guess in letters_guessed:
            print("You already guessed that letter.")
            continue

        letters_guessed.append(guess) #add's letter to the letters_guessed list

        if guess in secret_word:
            print(f"Woohoo! We've got a: {guess}")
        else:
            print("Sorry. :( That's not right")
            mistakes_made += 1

    # End of game
    if is_word_guessed(secret_word, letters_guessed):
        print(f"\n You did it! You guessed the word: {secret_word}")
    else:
        print(f"\n Oh no! Better luck next time! The word was: {secret_word}")

    play_again = input("Do you want to play again? (Y/N): ").lower()
    if play_again not in ["y","yes","yeah"]:
        print("Thanks for playing Sam's hangman! We hope to see you again soon! Bye! ")
        break
