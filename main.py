stages = [r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''', '''
  +---+
  |   |
      |
      |
      |
      |
=========
''']

#list
word_list = ["mage", "warrior", "hunter", "priest", "paladin"]

#ai
import random
chosen_word = random.choice(word_list)

#welcome
print("Welcome to Hangman!")

#lives
lives = ["❤︎", "❤︎", "❤︎", "❤︎", "❤︎", "❤︎"]
lives_number = len(lives)
lives_display = "".join(lives)
print(lives_display)

#word
place_holder = ""
for letter in chosen_word:
    place_holder += "_"
print(place_holder)

#logic
correct_word = []
while True:
    guess_fix = input("Guess a letter: ")
    guess = guess_fix.lower()

    display = ""
    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_word.append(letter)
        elif letter in correct_word:
            display += letter
        elif letter != chosen_word:
            display += "_"

    if guess not in correct_word:
        lives.pop()
        lives_number -= 1

    if "_" not in display:
        print(f"You guessed: {chosen_word}!")
        print("You win!")
        break

    lives_display = "".join(lives)
    if "❤︎" not in lives:
        print(f"Your word was: {chosen_word}!")
        print("Game Over!")
        break

    print(stages[lives_number])
    print(lives_display)
    print(display)
input()