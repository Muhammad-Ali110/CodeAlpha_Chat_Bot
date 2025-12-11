# CodeAlpha_Basic_Chatbot

## 💬 Basic Chatbot - Python Internship Task 4

This repository contains the solution for **Task 4: Basic Chatbot**, as part of the CodeAlpha Python Programming Internship.

The goal is to build a simple rule-based chatbot that can respond to specific user inputs like greetings and questions.

### Key Features

* **Rule-Based Logic:** Uses `if-elif` statements to map user inputs to specific responses.
* **Case Insensitivity:** Handles inputs regardless of capitalization (e.g., "Hello", "hello", "HELLO" all work).
* **Continuous Conversation:** Uses a `while` loop to keep the conversation going until the user says "bye".
* **Dynamic Response:** Can tell the current time using the `datetime` module.

### ⚙️ Concepts Used

* `strings`: Methods like `.lower()` and `.strip()` for text processing.
* `control flow`: `if-elif-else` for decision making.
* `loops`: `while` loop for sustaining the chat session.
* `functions`: Encapsulating logic within a reusable function.

### 🚀 How to Run

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/YourUsername/CodeAlpha_Basic_Chatbot.git](https://github.com/YourUsername/CodeAlpha_Basic_Chatbot.git)
    cd CodeAlpha_Basic_Chatbot
    ```
2.  **Run the Script:**
    ```bash
    python basic_chatbot.py
    ```

### 🗣️ Supported Commands

Try typing these into the console:
* "Hello" or "Hi"
* "How are you?"
* "What is your name?"
* "What time is it?"
* "Bye" (to exit)

### 📸 Example Output
```text
💬 Simple Chatbot (Type 'bye' to exit)
----------------------------------------
You: Hello there
Bot: Hi! How can I help you today?
You: How are you?
Bot: I'm fine, thanks! Just a computer program doing my job. How are you?
You: bye
Bot: Goodbye! Have a great day!