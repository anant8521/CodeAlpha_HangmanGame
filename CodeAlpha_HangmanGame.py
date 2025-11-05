import random

def play_hangman():
    # Words with corresponding hints
    words_with_hints = {
        "python": "A popular programming language known for simplicity.",
        "computer": "An electronic device that processes data.",
        "program": "A set of instructions written to perform a task.",
        "engineering": "The application of science and math to solve problems.",
        "college": "A place where students go for higher education.",  # ← comma added here

        # Birds
        "sparrow": "A small, brown bird commonly seen around houses.",
        "peacock": "The national bird of India, known for its colorful feathers.",
        "parrot": "A green bird that can imitate human speech.",
        "eagle": "A large bird of prey with excellent eyesight.",
        "owl": "A nocturnal bird that hoots and has large eyes.",
        "pigeon": "A grey bird often found in cities and temples.",
        "kingfisher": "A bright blue bird that catches fish near water.",
        "flamingo": "A tall pink bird that stands on one leg.",
        "woodpecker": "A bird that makes holes in tree trunks with its beak.",
        
        # Animals
        "elephant": "The largest land animal with a trunk.",
        "tiger": "A striped wild animal, also the national animal of India.",
        "rabbit": "A small animal with long ears that hops.",
        "dog": "A loyal pet often called 'man's best friend'.",
        "cat": "A soft, furry pet that likes milk and can purr.",

        # Objects
        "bicycle": "A vehicle with two wheels that you pedal to move.",
        "television": "A device used to watch shows and news.",
        "book": "A collection of pages containing written information.",
        "mobile": "A handheld device used for calling and internet."
    }

    # Choose random word and get its hint
    word, hint = random.choice(list(words_with_hints.items()))
    guessed_letters = []
    display_word = ["_"] * len(word)
    max_attempts = 6
    attempts = 0

    print("\n🎯 Welcome to the Hangman Game!")
    print("You have 6 chances to guess the correct word.")
    print(f"💡 Hint: {hint}")

    while attempts < max_attempts and "_" in display_word:
        print("\nWord: ", " ".join(display_word))
        print(f"Incorrect guesses left: {max_attempts - attempts}")
        guess = input("Enter a letter: ").lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Please enter a single letter only.")
            continue

        if guess in guessed_letters:
            print("❗ You already guessed that letter. Try again.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("✅ Correct guess!")
            for i in range(len(word)):
                if word[i] == guess:
                    display_word[i] = guess
        else:
            print("❌ Wrong guess!")
            attempts += 1

    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word:", word)
        return 10  # score for correct guess
    else:
        print("\n💀 Game Over! The correct word was:", word)
        return 0   # score for losing

# Main game loop with replay and score system
total_score = 0

while True:
    score = play_hangman()
    total_score += score
    print(f"🏆 Your current score: {total_score}")

    replay = input("\nDo you want to play again? (yes/no): ").lower()
    if replay != "yes":
        print("\n👋 Thanks for playing Hangman!")
        print(f"Your total score: {total_score}")
        break