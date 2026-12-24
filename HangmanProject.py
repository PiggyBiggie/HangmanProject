import pygame
import random

hangman_pictures = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
         |
    ==========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    ==========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    ==========
    """,
    """
      +--+
      |   |
      O   |
     /|\\  |
          |
          |
    =========
    """,
    """
      +---+

      |   |
      O   |
     /|\\  |
     /    |
          |
    =========
    """,
    """
      +---+

      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    """
    ]
PossibleVegetables = ["bell pepper", "lettuce", "cabbage", "bok choy", "spinach", "carrot", "beetroot","radish", "potato", "onion", "garlic", "celery", "broccoli", "cucumber", "pumpkin", "bean"];
PossibleAnimals = ["cat", "dog", "hamster", "parrot", "pigeon", "dove", "butterfly", "ant", "catterpiller", "guinea pig", "ferret", "cow", "chicken", "pig", "frog", "gecko", "salmon", "snake", "goldfish", "turtle", "spider", "octopus", "squid"]
PossibleFruits = ["apple", "banana", "date", "orange", "tangerine","kiwi","pear","lychee","tomato","watermelon","durian","starfruit","pineapple","grape","rasberry","blueberry","dragonfruit","mango","lemon","lime","grapefruit"];
PossibleOrgans = ["heart","liver","brain","pancreas","stomach","lungs","kidneys","skin","eyes","ears","esophagus","larynx","tongue","pharynx","trachea","gallbladder","bronchi"]
PossibleCountries = ["canada", "mexico","usa","panama","haiti","russia","china","mongolia","egypt","britain","italy","france","germany","denmark","sweden","norway","argentina","portugal","australia","india","pakistan","senegal","switzerland"]
PossibleCatagories = [PossibleCountries,PossibleOrgans,PossibleVegetables,PossibleAnimals,PossibleFruits]

ChosenCatagory = random.choice(PossibleCatagories);
SecretWord = random.choice(ChosenCatagory);
display = ["The catagory is", ChosenCatagory]
#Secret word will not start with capital
#display = ["_"] * len(SecretWord);
display = SecretWord;


def play_game():
    secret_word = random.choice(ChosenCatagory)
    guessed_letters = []
    wrong_letters = []
    wrong_guesses = 0

    print("\nWelcome to Hangman!")
    if ChosenCatagory == PossibleFruits:
        print("\nThe category is fruits!")
    elif ChosenCatagory == PossibleVegetables:
        print("\nThe category is vegetables!")
    elif ChosenCatagory == PossibleOrgans:
        print("\nThe category is organs in the human body!")
    elif ChosenCatagory == PossibleCountries:
        print("\nThe category is countries!")
        print("*Some countries use acronyms instead of their full name.")
    else:
        print("\nThe category is animals!")


    while wrong_guesses < 6:
        print(hangman_pictures[wrong_guesses])
        print("Wrong letters:", wrong_letters)
        print("Letters correctly guessed:", guessed_letters)
       # print("Word:", "_" * len(SecretWord))
        display = [letter if letter in guessed_letters else "_" for letter in secret_word]
        print("Word:", " ".join(display))
        shown_word = ""
        word_complete = True

        for letter in secret_word:
            if letter in guessed_letters:
                shown_word = shown_word + letter + " "
            else:
                shown_word = " "
                word_complete = False

      #  print("Word:", shown_word)

        if word_complete:
            print("You guessed the word! You win!")
            return

        guess = input("Guess one letter: ").strip().lower()

        if len(guess) != 1:
            print("Please enter one letter.\n")
        elif guess in guessed_letters or guess in wrong_letters:
            print("You already guessed that letter.\n")
        elif guess in secret_word:
            guessed_letters.append(guess)
            print("Good guess!\n")
        else:
            wrong_letters.append(guess)
            wrong_guesses = wrong_guesses + 1
            print("That letter is not in the word.\n")

        if wrong_guesses >= 6:
            print(hangman_pictures[wrong_guesses])
            print("Game over! The word was:", secret_word)
   


def main():
    play_again = "yes"

    while play_again == "yes":
        play_game()
        play_again = input("Play again? Type yes or no: ").strip().lower()

    print("Thanks for playing!")


main()