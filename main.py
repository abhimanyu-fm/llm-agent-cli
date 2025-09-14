import os
import sys
import json
from dotenv import load_dotenv
from models.factory import get_model
from tools.registry import get_tool_definitions_prompt, AVAILABLE_TOOLS

# --- System Prompt ---
SYSTEM_PROMPT = f"""You are a powerful assistant that can use tools to answer questions.

When a user asks a question, first decide if you can answer it directly or if you need to use a tool.
If you need to use a tool, you must respond with a JSON object that specifies the tool to use and its parameters. Your response should contain ONLY the JSON object and nothing else.

Available Tools:
{get_tool_definitions_prompt()}

Example Tool Call:
{{
  "tool_name": "web_search",
  "parameters": {{
    "query": "latest news on AI"
  }}
}}

If you have used a tool and received the result, use that information to provide a final, comprehensive answer to the user's original question.
"""

def main():
    """Main function for the CLI agent."""
    load_dotenv()

    model_identifier = os.getenv("MODEL_IDENTIFIER")
    if not model_identifier:
        print("Error: MODEL_IDENTIFIER not set in .env file.")
        sys.exit(1)

    print(f"Using model: {model_identifier}")
    try:
        model = get_model(model_identifier)
    except ValueError as e:
        print(f"Error initializing model: {e}")
        sys.exit(1)

    print("Connected to LLM. Type 'exit' to quit.")
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    
    while True:
        try:
            user_input = input("> ")
            if user_input.lower() == 'exit':
                break

            messages.append({"role": "user", "content": user_input})

            # --- Agentic Loop ---
            response_text = model.get_completion(messages)

            try:
                # Check if the model wants to use a tool
                tool_call = json.loads(response_text)
                tool_name = tool_call.get("tool_name")
                
                if tool_name in AVAILABLE_TOOLS:
                    print(f"---\nTool Call: {tool_name}\nParameters: {tool_call.get('parameters')}\n---")
                    tool_function = AVAILABLE_TOOLS[tool_name]
                    tool_result = tool_function(**tool_call.get("parameters"))
                    print(f"Tool Result: {tool_result}\n---")

                    # Send the result back to the model
                    messages.append({"role": "assistant", "content": response_text})
                    messages.append({"role": "tool", "content": tool_result})

                    final_response = model.get_completion(messages)
                    print(f"\n{final_response}\n")
                    messages.append({"role": "assistant", "content": final_response})
                else:
                    raise ValueError(f"Unknown tool: {tool_name}")

            except (json.JSONDecodeError, ValueError):
                # If it's not a valid tool call, treat it as a direct answer
                print(f"\n{response_text}\n")
                messages.append({"role": "assistant", "content": response_text})

        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()