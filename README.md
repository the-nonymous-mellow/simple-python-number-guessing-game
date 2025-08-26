# 🎯 Simple Python Number Guessing Game

This is a simple number guessing game written in Python. The program generates a random number between 0 and a user-specified upper limit, and the user tries to guess it.

## 🕹️ How It Works

1. The user is prompted to enter the top range of numbers to guess from.
2. A random number is generated between 0 and the user's number.
3. The user continues to guess until the correct number is found.
4. The program gives hints whether the guess is above or below the number.

## 📦 File Structure

```
simple-python-number-guessing-game/
├── README.md
└── number_guesser.py
```

## 🧠 Example Logic

```python
if user_guess == random_number:
    print("You got it right! (*-*)")
    break
elif user_guess > random_number:
    print("You were above the number!")
else:
    print("You were below the number")
```

## 🚀 How to Run

1. Make sure Python 3 is installed.
2. Run the program:

```bash
python number_guesser.py
```

## ✅ Requirements

- Python 3.x

No external libraries are required.

## 📄 License

Free for educational and personal use.

---

Created with ❤️ by Lebogang