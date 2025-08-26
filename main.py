from Words import word_list
import random


def game():
    word = random.choice(word_list)
    guessing_word = ''
    for letter in range(len(word)):
        guessing_word += '_'
    print(guessing_word)

    game_over = False
    correct_letters = []
    lives = 10

    while not game_over:

        guess = input('Guess a letter: ').lower()

        display = ''

        for letter in word:
            if letter == guess:
                display += letter
                correct_letters.append(letter)
            elif letter in correct_letters:
                display += letter
            else:
                display += '_'

        if guess not in word:
            lives -= 1

        print(display)
        print(f'You have {lives} lives left.')

        if '_' not in display:
            print('You won!')
            game_over = True
            print('Play Again? (y/n)')
            choice = input().lower()
            if choice == 'y':
                game()
            else:
                print('Thank you for playing!')

        if lives == 0:
            print('You lost!')
            game_over = True
            print('Play Again? (y/n)')
            choice = input().lower()
            if choice == 'y':
                game()
            else:
                print('Thank you for playing!')

game()