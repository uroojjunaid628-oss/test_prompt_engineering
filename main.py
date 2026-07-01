from dotenv import load_dotenv
from langchain_groq import ChatGroq
from prompts import PROMPTS
from scenario_data import SCENARIO_DATA

# Load environment variables
load_dotenv()

# Initialize LLM
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.6
)

print("LLM Prompt Testing Chatbot")

while True:

    print("\nAvailable Prompt Scenarios:\n")

    # Display all available prompts
    for i, key in enumerate(PROMPTS.keys(), start=1):
        print(f"{i}. {key.replace('_', ' ').title()}")

    print("0. Exit")

    # Take user's choice
    choice = input("\nSelect a scenario: ")

    if choice == "0":
        print("\nChatbot stopped.")
        break

    # Validate input
    if not choice.isdigit() or int(choice) not in range(1, len(PROMPTS) + 1):
        print("\nInvalid choice. Please try again.")
        continue

    # Get selected scenario
    scenario_name = list(PROMPTS.keys())[int(choice) - 1]

    # Load the prompt
    prompt_template = PROMPTS[scenario_name]

    # Load the corresponding scenario data
    scenario_text = SCENARIO_DATA[scenario_name]

    # Insert the scenario data into the prompt
    prompt = prompt_template.format(user_input=scenario_text)

    try:
        print("\nGenerating response...\n")

        response = llm.invoke(prompt)

        print("Bot:\n")
        print(response.content)
        print("-" * 60)

    except Exception as e:
        print(f"\nError: {e}")