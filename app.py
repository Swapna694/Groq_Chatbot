
import os
from groq import Groq
from dotenv import load_dotenv

# --------------------------------
# 1. Load environment variables
# --------------------------------

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

# --------------------------------
# 2. Connect to Groq
# --------------------------------

client = Groq(api_key=api_key)

# --------------------------------
# 3. Initialize conversation memory
# --------------------------------

messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant. Give simple and clear answers."
    }
]

print("=" * 40)
print("       GROQ AI CHATBOT")
print("=" * 40)
print("Ask me anything!")
print("Type 'exit' to stop.\n")

# --------------------------------
# 4. Interactive chatbot loop
# --------------------------------

while True:

    user_input = input("You: ").strip()

    # Check empty input
    if not user_input:
        print("Please enter a question.\n")
        continue

    # Exit chatbot
    if user_input.lower() == "exit":
        print("\nChatbot closed. Goodbye!")
        break

    # --------------------------------
    # 5. Store user message
    # --------------------------------

    messages.append({
        "role": "user",
        "content": user_input
    })

    try:

        # --------------------------------
        # 6. Send request with streaming
        # --------------------------------

        stream = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=messages,
            stream=True
        )

        print("\nAI: ", end="", flush=True)

        full_response = ""

        # --------------------------------
        # 7. Receive streaming chunks
        # --------------------------------

        for chunk in stream:

            content = chunk.choices[0].delta.content

            if content is not None:
                print(content, end="", flush=True)
                full_response += content

        print("\n")

        # --------------------------------
        # 8. Store AI response
        # --------------------------------

        messages.append({
            "role": "assistant",
            "content": full_response
        })

    except Exception as e:

        print("\nError:", e)

        # Remove unanswered user message
        messages.pop()

