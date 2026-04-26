
from game import play_game

def menu():
    print("Welcome to Stone - Paper - Scissors Game!")

    while True:
        play_game()

        again = input("\nDo you want to play again? (yes/no): ").lower().strip()

        if again != "yes":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    menu()

