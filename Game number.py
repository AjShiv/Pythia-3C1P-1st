import random

def choose_difficulty():
    print("Choose difficulty: (1) Easy (1-10) (2) Medium (1-50) (3) Hard (1-100)")
    while True:
        choice = input("Enter 1, 2, or 3: ").strip()
        if choice == '1':
            return 10, 6
        if choice == '2':
            return 50, 7
        if choice == '3':
            return 100, 8
        print("Invalid choice.")

def play_round():
    max_val, max_attempts = choose_difficulty()
    secret = random.randint(1, max_val)
    attempts = 0
    print(f"I'm thinking of a number between 1 and {max_val}. Type 'q' to quit this round.")
    while attempts < max_attempts:
        attempts += 1
        guess = input(f"Attempt {attempts}/{max_attempts} - Your guess: ").strip()
        if guess.lower() == 'q':
            print("Round aborted.")
            return False, None
        try:
            g = int(guess)
        except ValueError:
            print("Please enter a number.")
            attempts -= 1
            continue
        if g == secret:
            print(f"Correct! You found it in {attempts} attempts.")
            return True, attempts
        if g < secret:
            print("Higher.")
        else:
            print("Lower.")
    print(f"Out of attempts. The number was {secret}.")
    return False, None

def main():
    print("Welcome to Guess the Number!")
    best = None
    while True:
        won, attempts = play_round()
        if won and (best is None or attempts < best):
            best = attempts
            print(f"New best score: {best} attempts.")
        choice = input("Play again? (y/n): ").strip().lower()
        if choice != 'y':
            print("Goodbye.")
            break

if __name__ == "__main__":
    main()