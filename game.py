import random

def guess_game():
    print("==== Guess Number Game ====")
    secret = random.randint(1, 100)
    count = 0
    while True:
        try:
            num = int(input("Enter your guess (1-100): "))
            count += 1
            if num < secret:
                print("Too small! Try again.")
            elif num > secret:
                print("Too big! Try again.")
            else:
                print(f"You win! You used {count} attempts.")
                break
        except ValueError:
            print("Please input a valid number.")

if __name__ == "__main__":
    guess_game()
