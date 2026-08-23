# WPM Typing Test

A simple **WPM (Words Per Minute) Typing Test** built with Python and the `curses` library.

The program measures your typing speed and accuracy while you type randomly selected text from a `text.txt` file.

## Features

* Measures typing speed in **WPM**
* Calculates **typing accuracy**
* Randomly selects text from `text.txt`
* Shows:

  * Correct characters in yellow
  * Incorrect characters in red
  * Untyped characters in white
* Highlights the character currently being typed
* Supports **Backspace**
* Press **Enter** to finish the test
* Press **ESC** to cancel or exit
* Allows you to restart the test after completion
* Runs directly in the terminal

## Technologies Used

* **Python**
* **curses**
* `time`
* `random`

## Project Structure

```text
WPM-Typing-Test/
│
├── main.py
├── text.txt
└── README.md
```

## How It Works

1. The program displays a welcome screen.
2. Press any key to start the typing test.
3. A random paragraph is selected from `text.txt`.
4. Start typing the displayed text.
5. The program calculates your WPM while you type.
6. Characters are displayed with different colors depending on whether they are correct or incorrect.
7. Press **Enter** to finish the test.
8. Your final **WPM** and **accuracy** are displayed.

## WPM Calculation

The program uses the standard typing-test formula:

```text
WPM = characters typed / 5 / time in minutes
```

For example, if you type 250 characters in 1 minute:

```text
250 / 5 = 50 WPM
```

## Controls

| Key               | Action                        |
| ----------------- | ----------------------------- |
| Any Key           | Start the test                |
| Normal Characters | Type                          |
| Backspace         | Delete the previous character |
| Enter             | Finish the test               |
| ESC               | Cancel/Exit                   |

## Requirements

Python 3 must be installed on your computer.

The project uses Python's built-in libraries, so no external packages are required.

## Running the Project

Clone the repository:

```bash
git clone https://github.com/shweshd/WPM-Typing-Test.git
```

Navigate into the project folder:

```bash
cd WPM-Typing-Test
```

Run the program:

```bash
python main.py
```

## Example Result

```text
Typing Test Complete!

WPM: 52
Accuracy: 96%

Press any key to try again.
Press ESC to exit.
```

## Future Improvements

* Add a countdown timer
* Add difficulty levels
* Add a score history
* Save best WPM scores
* Add a typing progress bar
* Add more text samples
* Add a graphical user interface

## Purpose

This project was created to practice Python programming concepts such as:

* Functions
* Loops
* Conditional statements
* Lists
* File handling
* Exception handling
* Time calculations
* Random selection
* Terminal-based user interfaces

## License

This project is open-source and available for learning and educational purposes.
