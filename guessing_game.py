
import random
import json
import os

LEADERBOARD_FILE = "leaderboard.json"

LEVELS = {
    "1": ("Easy",   1,  50,  8),
    "2": ("Medium", 1, 100, 6),
    "3": ("Hard",   1, 200, 5),
}

def load_leaderboard():
    if os.path.exists(LEADERBOARD_FILE):
        with open(LEADERBOARD_FILE) as f:
            return json.load(f)
    return []

def save_leaderboard(board):
    with open(LEADERBOARD_FILE, "w") as f:
        json.dump(board, f, indent=2)

def show_leaderboard():
    board = load_leaderboard()
    if not board:
        print("No scores yet!")
        return
    print("\n=== LEADERBOARD ===")
    for i, entry in enumerate(sorted(board, key=lambda x: -x["score"])[:5], 1):
        print(f"{i}. {entry['name']:<15} {entry['score']} pts  [{entry['level']}]")

def play_game():
    name = input("Enter your name: ")
    print("\nDifficulty: 1-Easy  2-Medium  3-Hard")
    ch = input("Choose: ")
    if ch not in LEVELS:
        print("Invalid. Defaulting to Medium.")
        ch = "2"
    level_name, low, high, max_attempts = LEVELS[ch]
    secret = random.randint(low, high)
    print(f"\nGuess the number between {low} and {high}. You have {max_attempts} attempts.")
    for attempt in range(1, max_attempts + 1):
        try:
            guess = int(input(f"Attempt {attempt}/{max_attempts}: "))
        except ValueError:
            print("Enter a valid number.")
            continue
        if guess == secret:
            score = max(10, int(100 * (1 - (attempt-1)/max_attempts)))
            print(f"Correct! You got it in {attempt} attempt(s). Score: {score}")
            board = load_leaderboard()
            board.append({"name": name, "score": score, "level": level_name})
            save_leaderboard(board)
            return
        elif guess < secret:
            print("Too low!")
        else:
            print("Too high!")
    print(f"Out of attempts! The number was {secret}.")

def main():
    while True:
        print("\n=== Number Guessing Game ===")
        print("1. Play\n2. Leaderboard\n3. Exit")
        ch = input("Choose: ")
        if ch == "1": play_game()
        elif ch == "2": show_leaderboard()
        elif ch == "3": break

if __name__ == "__main__":
    main()
