def get_user_choice(choices):
    while True:
        user_choice = input("Choose stone, paper, or scissors: ").lower().strip()

        if user_choice in choices:
            return user_choice

        print("Invalid choice. Please try again.")


def decide_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "It's a tie!"

    winning_pairs = {
        "stone": "scissors",
        "paper": "stone",
        "scissors": "paper",
    }

    if winning_pairs[user_choice] == computer_choice:
        return "You win!"

    return "Computer wins!"

