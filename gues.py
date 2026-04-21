import random
import sys

DIFICULTIES ={
    "1":("Easy", 1, 50, 8),# Level 1:Guess from 1 to 50, 8 tries
    "2":("Medium", 1, 100, 10), #Level 2:Guess from 1 to 100, 10 tries
    "3":("Hard", 1, 200, 12), #Level 3:Guess from 1 to 200, 12 tries
}

def hot_cold_hint(guess: int, secret: int, last_distance: float | None) -> tuple[str, int]:
    dist = abs(guess - secret)
    if dist == 0:
        return "you got it!", 0
    if last_distance is not None:
        if dist < last_distance:
            hint = "getting warmer" 
        elif dist > last_distance:
            hint = "getting colder"
        else:
            hint = "same distance - try a different number"
        return hint, dist
    
    if dist <= 5:
        return "Burning hot", dist
    elif dist <= 15:
        return "warm", dist
    elif dist <= 40:
        return "cool", dist
    else:
        return "cold", dist
def play_round (name:str, low:int, high:int, max_attempts:int) -> bool:
    secret = random.randint(low, high)
    last_dist:float | None = None
    guess_left = max_attempts 
    attempt_num = 0
    
    print(f"hello,{name}! i'm thinking of a number between {low} and {high}. You have {max_attempts} attempts")
    
    while guess_left > 0:
        attempt_num += 1
        raw = input(f"guess {attempt_num} ({guess_left} left):").strip()                      
        
        try:
            guess = int(raw)
        except ValueError:
            attempt_num -= 1
            print("Please enter a valid number.")
            continue
        
        if guess < low or guess > high:
            attempt_num -= 1
            print(f"please enter a number between {low} and {high}.")
            continue

        if guess == secret:
            print(f"great job, {name}! You guessed the number in {attempt_num} attempts")
            return True

        guess_left -= 1
        hint, last_dist = hot_cold_hint(guess, secret, last_dist)
        print(f"{hint}")

    if guess_left == 0:
        print(f"Sorry, {name}. You've run out of attempts. The number was {secret}.")
        return False

def choose_difficulty() -> tuple[str, int, int, int]:
    print("Choose a difficulty level:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    choice = input("Enter your choice(1-3):").strip()
    
    if choice not in DIFICULTIES:
        print("Invalid choice. Defaulting to Easy.")
        choice = "1"
    
    label, low, high, attempts = DIFICULTIES[choice]
    return label, low, high, attempts
    
def main() -> None:
    name = input("What is your name:").strip()
    if not name:
        name = "Player"
    streak = 0 #wins in a row right now
    best_streak = 0 #best streak archieved
    
    while True:
        _, low, high, max_attempts = choose_difficulty()
        if play_round(name, low, high, max_attempts):
            streak += 1
            if streak > best_streak:
                best_streak = streak
        
        else:
            streak = 0
            
        play_again = input("Do you want to play again? (yes/no):").strip().lower()
        if play_again != "yes":
            break
    
    print(f"Thanks for playing, {name}! Your best streak was {best_streak}.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGame interrupted. Thank you for playing!")
        sys.exit(0)