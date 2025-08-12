import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys

load_dotenv()
api_key = os.environ.get('GEMINI_API_KEY')
client = genai.Client(api_key=api_key)
args = sys.argv

def main():
   messages = [
types.Content(role='user', parts=[types.Part(text=args[1])])
   ]
   response = client.models.generate_content(
     model= 'gemini-2.0-flash-001',
     contents= messages
   )
   meta = response.usage_metadata
   print(response.text)

   if len(args) >= 2 and args[2] == '--verbose':
    print('User prompt: ', messages[0].parts[0].text)
    print('Prompt tokens: ', meta.prompt_token_count)
    print('Response tokens: ', meta.candidates_token_count)



if __name__ == "__main__":
    main()
