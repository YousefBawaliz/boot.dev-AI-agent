import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

user_prompt = ""
verbose = False
if len(sys.argv) > 1:
    user_prompt = sys.argv[1]
    if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
        verbose = True
else:
    print("System argument not provided")
    sys.exit(1)


messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]


response = client.models.generate_content(
    model="gemini-2.0-flash-001",
    contents=messages,
)

if verbose:
    print(response.text)
    print(f"User prompt: {sys.argv[1]}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count }")
else:
    print(response.text)



# if len(sys.argv) > 1:
#     response = client.models.generate_content(
#         model='gemini-2.0-flash-001', contents=f"{sys.argv[1]}"
#     )
# else:
#     print("System argument not provided")
#     sys.exit(1)
