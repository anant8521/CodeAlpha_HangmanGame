# 🪢 Hangman Game (Python Project)

## 🎯 Overview
This is a simple **text-based Hangman Game** built using **Python**.  
The player has to guess a randomly selected word one letter at a time within **6 incorrect attempts**.  
Each word comes with a **hint** to make the game easier and more fun!

---

## 🧠 Features
- 🎮 **Interactive Gameplay:** Guess letters to complete the hidden word.  
- 💡 **Hint System:** Displays a helpful clue for each word.  
- 🏆 **Score System:** Gain 10 points for every correct word guessed.  
- 🔁 **Replay Option:** Play multiple rounds without restarting the program.  
- ⚙️ **Input Validation:** Accepts only one alphabet letter per guess.  
- 📚 **Word Categories:** Includes birds, animals, and common objects.

---

## 🐍 Technologies Used
- **Python 3.x**
- Built-in libraries only (no external dependencies)
- Uses:
  - `random` module for word selection  
  - `while` loops and `if-else` for game logic  
  - `lists` and `strings` for word display and checking

---

## 📋 How to Run

1. **Clone or download** this project folder.  
2. Make sure you have **Python 3** installed on your system.  
3. Open a terminal (or command prompt) in the project directory.  
4. Run the program using:

   ```bash
   python hangman.py
   ```

5. Follow the on-screen instructions to guess the letters.

---

## 🧩 Example Gameplay

```
🎯 Welcome to the Hangman Game!
You have 6 chances to guess the correct word.
💡 Hint: A tall pink bird that stands on one leg.

Word: _ _ _ _ _ _ _ _
Incorrect guesses left: 6
Enter a letter: f
✅ Correct guess!

Word: f _ _ _ _ _ _ _
Incorrect guesses left: 6
Enter a letter: o
❌ Wrong guess!
```

---

## 🐦 Word List
Includes a mix of **birds, animals, and objects**, such as:
- Birds: `sparrow`, `peacock`, `parrot`, `eagle`, `owl`, `pigeon`, `kingfisher`, `flamingo`, `woodpecker`
- Animals: `elephant`, `tiger`, `rabbit`, `dog`, `cat`
- Objects: `computer`, `bicycle`, `television`, `book`, `mobile`
- Others: `python`, `college`, `engineering`, `program`

---

## 👨‍💻 Author
**Anant Kiranmauli**  
Electrical Engineering Department  
Government Polytechnic, Munger  

---

## 🏁 Future Improvements
- 🧩 Add category selection (Birds, Animals, Objects)
- 🧍‍♂️ Display simple ASCII Hangman figure after each wrong guess
- 🕹️ Add difficulty levels (Easy, Medium, Hard)

---

## 📜 License
This project is open-source and free to use for educational purposes.
