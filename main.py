import os
import sys
from dotenv import load_dotenv
from models.factory import get_model

def main():
    """Main function for the CLI agent."""
    load_dotenv()  # Load environment variables from .env file

    # --- Model Selection ---
    # You can change this identifier to switch models.
    # Examples:
    # model_identifier = "gemini/gemini-1.5-pro-latest"
    # model_identifier = "self-hosted/Llama-3-8B-Instruct"
    model_identifier = os.getenv("MODEL_IDENTIFIER")
    if not model_identifier:
        print("Error: MODEL_IDENTIFIER environment variable not set.")
        print("Please set it in your .env file to e.g., 'gemini/gemini-1.5-pro-latest'")
        sys.exit(1)

    print(f"Using model: {model_identifier}")

    try:
        model = get_model(model_identifier)
    except ValueError as e:
        print(f"Error initializing model: {e}")
        sys.exit(1)

    # --- Chat Loop ---
    print("Connected to LLM. Type 'exit' to quit.")
    messages = []
    while True:
        try:
            user_input = input("> ")
            if user_input.lower() == 'exit':
                break

            messages.append({"role": "user", "content": user_input})
            
            # Get completion from the selected model
            response = model.get_completion(messages)
            
            print(f"\n{response}\n")
            messages.append({"role": "assistant", "content": response})

        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"An error occurred: {e}")
            # Optionally, you might want to clear messages on error
            # messages = []

if __name__ == "__main__":
    main()
