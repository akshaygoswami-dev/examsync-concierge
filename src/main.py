import asyncio
import sys
from google import genai

# Default prompt if nothing is passed in the terminal
USER_PROMPT = "Hello, introduce yourself as the ExamSyncCoordinator."

# If a custom prompt is provided via terminal, use it
if len(sys.argv) > 1:
    USER_PROMPT = " ".join(sys.argv[1:])

async def main():
    try:
        client = genai.Client()
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=USER_PROMPT
        )
        print(f"\n--- Prompt: {USER_PROMPT} ---")
        print(response.text)
        print("-" * 30)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())