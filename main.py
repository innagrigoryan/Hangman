from Hangmanart import stages, word_list
import random


chosen_word = random.choice(word_list)
word_length  = len(chosen_word)


end_of_game = False
lives = 6

display = []
for _ in range(word_length):
    display += "_"
while not end_of_game:
    guess = input("Guess a letter:   ".lower())

    if guess in display:
        print(f"you've already guessed {guess}")

    for position in range(word_length):
        letter = chosen_word[position]
        # print(f"Current position: {position}\n")
        if letter == guess:
            display[position] = letter
    if guess not in chosen_word:
        print(f"You guessed {guess}, that's not in the word. You lost a life.")
        lives -= 1
        if lives == 0:
            end_of_game = True
            print("you lose")
    print(f"{' '.join(display)}")

    if "_" not in display:
        end_of_game = True
        print('you win')
    print(stages[lives])

    

    
