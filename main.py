import random

TOTAL_ROUNDS = 8
MAX_ATTEMPTS = 6
PASS_SCORE = 5

WORD_BANK = [
    ("python", "A popular programming language.", "technology"),
    ("variable", "Stores a value in code.", "technology"),
    ("compiler", "Turns source code into machine code.", "technology"),
    ("network", "Computers connected together.", "technology"),
    ("library", "A collection of reusable code.", "technology"),
    ("planet", "Earth is one.", "science"),
    ("gravity", "Force that pulls objects toward Earth.", "science"),
    ("oxygen", "Gas we breathe.", "science"),
    ("energy", "Ability to do work.", "science"),
    ("volcano", "Mountain that can erupt.", "science"),
    ("guitar", "A musical instrument with strings.", "music"),
    ("melody", "A musical tune.", "music"),
    ("rhythm", "Pattern of beats in music.", "music"),
    ("chorus", "Repeated section in many songs.", "music"),
    ("concert", "A live music performance.", "music"),
    ("castle", "A large fortified building.", "history"),
    ("empire", "A group of territories ruled by one power.", "history"),
    ("legend", "A story passed down over time.", "history"),
    ("battle", "A fight between armies.", "history"),
    ("ancient", "Belonging to very old times.", "history"),
]


def masked_word(word, guessed_letters):
    return " ".join([ch if ch in guessed_letters else "_" for ch in word])


def is_word_solved(word, guessed_letters):
    return all(ch in guessed_letters for ch in word)


def ask_guess(used_values):
    while True:
        guess = input("  Guess a letter or the whole word: ").strip().lower()

        if not guess:
            print("  Please enter something.")
            continue

        if not guess.isalpha():
            print("  Use letters only (a-z).")
            continue

        if guess in used_values:
            print("  You already tried that. Pick something new.")
            continue

        return guess


def play_round(round_number, total_rounds, word_entry):
    word, hint, category = word_entry
    guessed_letters = set()
    used_values = set()
    attempts_left = MAX_ATTEMPTS

    print("=" * 60)
    print(f"Round {round_number}/{total_rounds}")
    print(f"Category: {category.title()}")
    print(f"Hint: {hint}")

    while attempts_left > 0:
        print()
        print(f"Word: {masked_word(word, guessed_letters)}")
        print(f"Attempts left: {attempts_left}")

        if used_values:
            tried = ", ".join(sorted(used_values))
            print(f"Tried: {tried}")

        guess = ask_guess(used_values)
        used_values.add(guess)

        if len(guess) == 1:
            if guess in word:
                guessed_letters.add(guess)
                print("  Correct letter.")
            else:
                attempts_left -= 1
                print("  Wrong letter.")
        else:
            if guess == word:
                print("  Perfect. You guessed the whole word.")
                return True, MAX_ATTEMPTS - attempts_left
            attempts_left -= 1
            print("  Wrong word guess.")

        if is_word_solved(word, guessed_letters):
            print(f"  Nice. You solved it: {word}")
            return True, MAX_ATTEMPTS - attempts_left

    print(f"  Out of attempts. The word was: {word}")
    return False, MAX_ATTEMPTS


def play_game():
    score = 0
    summary = []

    print("=" * 60)
    print("WORD CHALLENGE")
    print("=" * 60)
    print(f"Rounds: {TOTAL_ROUNDS}")
    print(f"Attempts per round: {MAX_ATTEMPTS}")
    print(f"Pass score: {PASS_SCORE}/{TOTAL_ROUNDS}")
    input("Press ENTER to begin...")

    selected_words = random.sample(WORD_BANK, k=TOTAL_ROUNDS)

    for index, entry in enumerate(selected_words, start=1):
        won, misses = play_round(index, TOTAL_ROUNDS, entry)
        word, _, category = entry

        if won:
            score += 1

        summary.append((category, word, won, misses))

    print()
    print("=" * 60)
    print("FINAL RESULT")
    print("=" * 60)
    print(f"Score: {score}/{TOTAL_ROUNDS}")

    if score >= PASS_SCORE:
        print("Result: You passed.")
    else:
        print("Result: Keep practicing and try again.")

    print()
    print("Round breakdown:")
    for idx, (category, word, won, misses) in enumerate(summary, start=1):
        status = "WIN" if won else "LOSE"
        print(
            f"  {idx:2}. [{category}] {status} | word={word} | wrong attempts={misses}"
        )


def main():
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing.")
            break


if __name__ == "__main__":
    main()
