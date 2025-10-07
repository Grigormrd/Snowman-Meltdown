import random

# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]

# Snowman ASCII Art stages
STAGES = [
    # Stage 0: Full snowman
    """
      ___  
     /___\\ 
     (o o) 
     ( : ) 
     ( : ) 
    """,
    # Stage 1: Bottom part starts melting
    """
      ___  
     /___\\ 
     (o o) 
     ( : ) 
    """,
    # Stage 2: Only the head remains
    """
      ___  
     /___\\ 
     (o o) 
    """,
    # Stage 3: Snowman completely melted
    """
      ___  
     /___\\ 
    """
]

def get_random_word():
    """Selects a random word from the list."""
    return random.choice(WORDS)

def display_game_state(mistakes, secret_word, guessed_letters):
    """Zeigt aktuelle ASCII-Phase + Wortfortschritt."""
    stage_index = min(mistakes, len(STAGES) - 1)  # safety guard
    print(STAGES[stage_index])

    # Wort mit Unterstrichen/aufgedeckten Buchstaben anzeigen
    display_word = []
    for letter in secret_word:
        display_word.append(letter if letter in guessed_letters else "_")
    print("Word:", " ".join(display_word))
    print(f"Mistakes: {mistakes}/{len(STAGES)-1}")
    print(f"Guessed: {', '.join(sorted(guessed_letters)) if guessed_letters else '-'}\n")

def play_game():
    secret_word = get_random_word()
    guessed_letters = set()
    mistakes = 0

    print("Welcome to Snowman Meltdown!")
    print("(Type '!' to quit)\n")

    # Einfache Spielschleife (noch ohne „volle“ Logik – reicht für diesen Schritt)
    while True:
        display_game_state(mistakes, secret_word, guessed_letters)

        guess = input("Guess a letter: ").lower().strip()
        if guess == "!":
            print("Bye!")
            break
        if not guess.isalpha() or len(guess) != 1:
            print("Bitte gib genau EINEN Buchstaben ein.\n")
            continue
        if guess in guessed_letters:
            print("Den Buchstaben hast du schon geraten.\n")
            continue

        guessed_letters.add(guess)

        # Für diesen Schritt: Fehler hochzählen, wenn Buchstabe nicht im Wort
        if guess not in secret_word:
            mistakes += 1

        # Abbruchbedingungen (nur fürs Testen der Phasen)
        if mistakes >= len(STAGES) - 1:
            display_game_state(mistakes, secret_word, guessed_letters)
            print(f"Der Schneemann ist geschmolzen! Das Wort war: {secret_word}")
            break

        # (Optional) Gewinnbedingung – schadet nicht, auch wenn noch nicht gefordert
        if all(letter in guessed_letters for letter in secret_word):
            display_game_state(mistakes, secret_word, guessed_letters)
            print("Stark! Du hast das Wort erraten!")
            break

if __name__ == "__main__":
    play_game()