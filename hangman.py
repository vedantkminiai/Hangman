import random
#generate word
def generate_word():
    words = ["hello", "world", "find", "now", "think"]
    hangman = random.choice(words)
    return hangman

#updates word after guessing a letter
def update_word(new_hangman):
    word_hidden = ""
    for i in new_hangman:
        word_hidden+=i
    return word_hidden

#main     
y = True
while True:
    if y == False:
        try_again = input("Do you want to guess another word? Enter y or n> ")
        if try_again == "y":
            y = True
            print()
        elif try_again == "n":
            print("GAME OVER")
            break
        else:
            print("Invalid input")
    chosen_word = generate_word()
    new_hangman = []
    for i in chosen_word:
       new_hangman.append("*")
    tries = 0
    while y:
        updated_word = update_word(new_hangman)
        #asks the user for a guess and checks if the guess is valid
        while True:
            check = True
            guess = input(f"(Guess) Enter a letter in word {updated_word} > ")
            if len(guess) > 1:
                print("Please enter 1 letter")
                check = False
            if guess.isalpha() == False:
                print("Please enter a letter")
                check = False
            if check == True:
                break   
        tries+=1
        already = False
        #checks and reveals if the letter is in word
        for i in range(len(chosen_word)):
            if chosen_word[i] == guess and new_hangman[i] == guess:
                already = True
                tries -= 1
            if chosen_word[i] == guess:
                new_hangman[i] = guess
        #outputs if the letter was already entered
        if already:
           print(f"    {guess} is already in the word") 
        x = "*" in new_hangman
        #if the user runs out of attempts before guessing the word fully
        if tries >= 5 and x == True:
            print(f"Aw you ran out of attempts, the word was {chosen_word}\n")
            y = False
        #if the user guesses the word fully, outputs how many guesses it took
        if x == False:
            print(f"The word is {chosen_word}. You missed {tries} time(s)\n")
            y = False
