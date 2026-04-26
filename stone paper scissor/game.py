import random

from utils import get_user_choice, decide_winner


def play_game():
    choices = ["stone", "paper", "scissors"]

    user_choice = get_user_choice(choices)
    computer_choice = random.choice(choices)

    print(f"Computer chose: {computer_choice}")
    print(decide_winner(user_choice, computer_choice))


if __name__ == "__main__":
    play_game()

