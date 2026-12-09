from number_game import play_number
from word_game import play_word
from quiz_game import play_quiz

if play_number() and play_word() and play_quiz():
    print("Congratulations! You win!")
else:
    print("Game over!")
