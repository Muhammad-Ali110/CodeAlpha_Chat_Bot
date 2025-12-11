import random
import datetime

def get_bot_response(user_input):
    """
    Analyzes user input and returns a predefined response.
    Includes normalization to handle case-insensitivity.
    """
    # Normalize input: strip whitespace and convert to lowercase
    normalized_input = user_input.strip().lower()

    # Rule-based logic (If-Elif structure)
    
    # 1. Greeting
    if "hello" in normalized_input or "hi" in normalized_input:
        return "Hi! How can I help you today?"
    
    # 2. Status Check
    elif "how are you" in normalized_input:
        return "I'm fine, thanks! Just a computer program doing my job. How are you?"
    
    # 3. Name Inquiry
    elif "your name" in normalized_input or "who are you" in normalized_input:
        return "I am a simple Chatbot created by a CodeAlpha Intern."
    
    # 4. Time Check (Dynamic response)
    elif "time" in normalized_input:
        current_time = datetime.datetime.now().strftime("%H:%M")
        return f"The current time is {current_time}."

    # 5. Exit Trigger
    elif "bye" in normalized_input or "goodbye" in normalized_input:
        return "Goodbye! Have a great day!"
    
    # 6. Fallback response for unrecognized inputs
    else:
        return "I'm sorry, I don't understand that. Try saying 'Hello', 'How are you', or 'Bye'."

def run_chatbot():
    """
    Main loop for the chatbot.
    """
    print("💬 Simple Chatbot (Type 'bye' to exit)")
    print("-" * 40)
    
    while True:
        try:
            user_text = input("You: ")
            
            # Prevent empty inputs
            if not user_text:
                continue
            
            response = get_bot_response(user_text)
            print(f"Bot: {response}")
            
            # Check for exit condition within the loop to break
            if "bye" in user_text.lower() or "goodbye" in user_text.lower():
                break
                
        except (KeyboardInterrupt, EOFError):
            print("\nBot: Exiting... Goodbye!")
            break

if __name__ == "__main__":
    run_chatbot()