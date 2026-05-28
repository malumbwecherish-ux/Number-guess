import random
import sys

DIFFICULTIES = (
    ("1", "Easy", 1, 50, 8),
    ("2", "Medium", 1, 100, 10),
    ("3", "Hard", 1, 200, 12),
)

def hot_cold_hint(guess: int, secret: int, last_distance: int) -> tuple:
    dist = abs(guess - secret)
    if dist == 0:
        return "you got it!", 0.0
    if dist <= 5:
        return "burning hot", dist
    elif dist <= 15:
        return "Warm", dist
    elif dist <= 40:
        return "Cool", dist
    else:
        return "Ice cold", dist

def play_game(name: str, low: int, high: int, max_attempts: int) -> bool: 
    secret = random.randint(low, high)
    last_distance = None
    guess_left = max_attempts
    attempts = 0
    
    print(f"Hello {name}! I'm thinking of a number between {low} and {high}")
    while guess_left > 0:
        try:
            raw = input("Guess a number: ")
            guess = int(raw)
        except ValueError:
            print("Please enter a valid integer.")
            continue
        if guess < low or guess > high:
            print(f"Please enter a number between {low} and {high}.")
            continue
        
        attempts += 1
        if guess == secret:
            print(f"Great job, {name}! You've guessed the number in {attempts} attempts!")
            return True
        
        hint, last_distance = hot_cold_hint(guess, secret, last_distance)
        print(f"{hint}")
        
        guess_left -= 1
        if guess_left == 0:
            print(f"Sorry, {name}. You've ran out of attempts. The number was {secret}.")
            return False

def choose_difficulty() -> tuple[str, int, int, int]:
    print("Choose a difficulty level:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    
    choice = input("Enter your choice (1, 2, or 3): ").strip()
    if choice not in [d[0] for d in DIFFICULTIES]:
        print("Invalid choice. Defaulting to Easy.")
        choice = "1"
    
    for difficulty in DIFFICULTIES:
        if difficulty[0] == choice:
            label, low, high, max_attempts = difficulty[1], difficulty[2], difficulty[3], difficulty[4]
            return label, low, high, max_attempts
            
def main() -> None:
    name = input("What's your name? ").strip()
    if not name:
        name = "Player"
    
    streak = 0  # wins in a row right now
    best_streak = 0  # best streak achieved
        
    while True:
        label, low, high, max_attempts = choose_difficulty()
    
        if play_game(name, low, high, max_attempts):
            streak += 1
            best_streak = max(best_streak, streak)
        else:
            streak = 0
        
        print(f"Current streak: {streak}, Best streak: {best_streak}")
        
        play_again = input("Do you want to play again? (y/n) ").strip().lower()
        if play_again != 'y':
            print("Thanks for playing! Goodbye!")
            break
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGame interrupted.Thanks for playing! Goodbye!")
        sys.exit(0)