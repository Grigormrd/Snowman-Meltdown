import random
from ascii_art import STAGES

# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]

def get_random_word() -> str:
    """Select a random word from WORDS."""
    return random.choice(WORDS)

def build_display_word(secret_word: str, guessed_letters: set[str]) -> str:
    """Return the masked display word with underscores for unguessed letters."""
    return " ".join([ch if ch in guessed_letters else "_" for ch in secret_word])

def display_game_state(mistakes: int, secret_word: str, guessed_letters: set[str]) -> None:
    """Show current ASCII stage, word progress, mistakes and guessed letters."""
    stage_index = min(mistakes, len(STAGES) - 1)
    print(STAGES[stage_index])
    print("Word:", build_display_word(secret_word, guessed_letters))
    print(f"Mistakes: {mistakes}/{len(STAGES)-1}")
    print(f"Guessed: {', '.join(sorted(guessed_letters)) if guessed_letters else '-'}\n")

def is_word_revealed(secret_word: str, guessed_letters: set[str]) -> bool:
    """Check if all letters of secret_word have been guessed."""
    return all(ch in guessed_letters for ch in secret_word)

def play_game() -> None:
    """Main loop: prompt for letters until win or max mistakes reached."""
    secret_word = get_random_word()
    guessed_letters: set[str] = set()
    mistakes = 0
    max_mistakes = len(STAGES) - 1

    print("Welcome to Snowman Meltdown!")
    print("(Type '!' to quit)\n")

    while True:
        display_game_state(mistakes, secret_word, guessed_letters)

        guess = input("Guess a letter: ").lower().strip()
        if guess == "!":
            print("Abbruch. Bis zum nächsten Mal!")
            break

        # Validate input
        if not (len(guess) == 1 and guess.isalpha()):
            print("Bitte gib genau EINEN Buchstaben (a–z) ein.\n")
            continue
        if guess in guessed_letters:
            print("Den Buchstaben hast du schon versucht.\n")
            continue

        # Update state
        guessed_letters.add(guess)
        if guess not in secret_word:
            mistakes += 1
            print("Falsch geraten.\n")
        else:
            print("Treffer!\n")

        # Check end conditions
        if is_word_revealed(secret_word, guessed_letters):
            display_game_state(mistakes, secret_word, guessed_letters)
            print("Stark! Du hast den Schneemann gerettet! 🥳")
            break

        if mistakes >= max_mistakes:
            display_game_state(mistakes, secret_word, guessed_letters)
            print(f"Der Schneemann ist geschmolzen. Das Wort war: {secret_word} ❄️")
            break