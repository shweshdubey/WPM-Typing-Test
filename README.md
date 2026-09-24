# ⌨️ WPM Typing Test

A **desktop typing-speed application built with Python and Tkinter** that measures your **Words Per Minute (WPM)** and **typing accuracy** while you type randomly selected text.

The application provides real-time feedback by highlighting correctly typed, incorrectly typed, and untyped characters.

---

## ✨ Features

* 🚀 Measures typing speed in **WPM (Words Per Minute)**
* 🎯 Calculates **typing accuracy**
* 📝 Randomly selects text from `text.txt`
* 🟢 Highlights correctly typed characters
* 🔴 Highlights incorrectly typed characters
* ⚪ Displays untyped characters
* 🔎 Underlines the character currently being typed
* ⌫ Supports **Backspace**
* 📊 Displays live WPM and accuracy
* 🔄 Restart the test with a new random text
* 🖥️ Clean desktop GUI built with **Tkinter**
* 💬 Displays final WPM and accuracy after completing the test
* 📁 Uses an external text file for customizable typing passages

---

## 🖥️ Interface

The application provides a simple dark-themed interface containing:

* Typing area
* Current-character indicator
* Live WPM counter
* Live accuracy counter
* Restart button
* Exit button
* Completion result dialog

---

## 🛠️ Technologies Used

| Technology  | Purpose                          |
| ----------- | -------------------------------- |
| **Python**  | Core programming language        |
| **Tkinter** | Desktop graphical user interface |
| **time**    | Timing and WPM calculation       |
| **random**  | Selecting random typing passages |

All libraries used by the project are included with Python, so **no external packages are required**.

---

## 📂 Project Structure

```text
WPM-Typing-Test/
│
├── main.py          # Main application
├── text.txt         # Typing passages
└── README.md        # Project documentation
```

---

## ⚙️ How It Works

### 1. Load a random passage

The program reads the available passages from `text.txt` and randomly selects one.

### 2. Start the timer

The timer starts when the user begins typing.

### 3. Track keyboard input

Every character typed by the user is compared with the corresponding character in the target text.

### 4. Provide visual feedback

Characters are displayed according to their current state:

* 🟢 **Green** → Correct
* 🔴 **Red** → Incorrect
* ⚪ **Gray/White** → Not typed yet
* Underlined → Current character

### 5. Calculate WPM

The application continuously calculates typing speed while the test is running.

### 6. Calculate accuracy

Accuracy is calculated using the number of correctly typed characters compared with the total number of characters typed.

### 7. Complete the test

The test automatically finishes when the entire passage has been typed and displays the final result.

---

## 📐 WPM Calculation

The project uses the standard typing-test convention of **5 characters = 1 word**.

```text
WPM = Characters Typed / 5 / Time in Minutes
```

### Example

If you type **250 characters in 1 minute**:

```text
250 / 5 / 1
= 50 WPM
```

Therefore:

```text
WPM = 50
```

---

## 🎯 Accuracy Calculation

Accuracy is calculated using:

```text
Accuracy = Correct Characters / Total Characters Typed × 100
```

### Example

If you type:

```text
100 characters
```

and:

```text
96 characters are correct
```

Then:

```text
96 / 100 × 100
= 96%
```

Result:

```text
Accuracy = 96%
```

---

## 🎮 Controls

| Control                 | Action                        |
| ----------------------- | ----------------------------- |
| **Keyboard characters** | Type the displayed text       |
| **Backspace**           | Delete the previous character |
| **Restart**             | Start a new typing test       |
| **Exit**                | Close the application         |

---

## 📋 Requirements

* **Python 3.x**
* Tkinter

Tkinter is included with most standard Python installations.

No third-party Python packages are required.

---

## 🚀 Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/shweshd/WPM-Typing-Test.git
```

### 2. Navigate to the project

```bash
cd WPM-Typing-Test
```

### 3. Run the application

```bash
python main.py
```

---

## 📝 Adding Your Own Typing Text

You can customize the typing passages by editing:

```text
text.txt
```

Place each passage on a separate line.

Example:

```text
Python is a powerful programming language used for automation and software development.
The quick brown fox jumps over the lazy dog.
Learning programming requires practice, consistency, and problem solving.
```

The application will randomly select one of the available passages each time a test starts.

---

## 📊 Example Result

```text
Typing Test Complete!

WPM: 52
Accuracy: 96%
```

---

## 🧠 Python Concepts Practiced

This project was built to practice several fundamental Python concepts:

* Functions
* Classes and objects
* Loops
* Conditional statements
* Strings
* Lists
* File handling
* Exception handling
* Random selection
* Time calculations
* Keyboard event handling
* GUI programming
* Object-oriented programming

---

## 🔮 Future Improvements

Planned improvements include:

* ⏱️ Countdown timer
* 🎚️ Multiple difficulty levels
* 📈 Typing performance history
* 🏆 Best WPM tracking
* 💾 Persistent score storage
* 📊 Typing progress bar
* 📝 Larger text library
* ⌨️ Keyboard heatmap
* 📅 Daily typing challenges
* 📈 WPM performance graphs
* ⚙️ Custom test duration
* 🎨 Additional GUI themes

---

## 🎯 Purpose

This project was created as a practical Python project to strengthen skills in:

* Python programming
* Object-oriented programming
* File handling
* GUI development
* Event-driven programming
* Time-based calculations
* User input processing

It also demonstrates how a simple terminal-based concept can be developed into a **desktop graphical application**.

---

## 📄 License

This project is open-source and available for **learning and educational purposes**.
