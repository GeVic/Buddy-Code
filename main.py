import os
import sys
from dotenv import load_dotenv

from google import genai
from google.genai import types

from functions.get_files_info import schema_get_files_info, get_files_info
from functions.write_file import schema_write_file, write_file
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file


load_dotenv()
api_key = os.environ.get('GEMINI_API_KEY')
client = genai.Client(api_key=api_key)
args = sys.argv
working_directory = "./calculator"

function_map = {
    "get_file_content": get_file_content,
    "get_files_info": get_files_info,
    "run_python_file": run_python_file,
    "write_file": write_file,
}

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.

IMPORTANT: You are already working in the 'calculator' directory. All paths you provide should be relative to this current working directory.
"""


def call_function(function_call_part, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    if function_call_part.name in function_map:
        function_call_part.args['working_directory'] = working_directory
        result = function_map[function_call_part.name](**function_call_part.args)
        return types.Content(
            role="user",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"result": result},
                )
            ],
        )
    else:
        return types.Content(
            role="user",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ],
        )


def extract_function_calls(response):
    """Extract function calls from the response candidates."""
    function_calls = []
    if response.candidates and len(response.candidates) > 0:
        candidate = response.candidates[0]
        if candidate.content and candidate.content.parts:
            for part in candidate.content.parts:
                if hasattr(part, 'function_call') and part.function_call:
                    function_calls.append(part.function_call)
    return function_calls


def append_candidates_to_messages(response, messages):
    """Append candidate contents to the messages list."""
    if response.candidates:
        for item in response.candidates:
            if item.content:
                messages.append(item.content)


def process_function_calls(function_calls, messages, verbose):
    """Process and execute function calls, appending results to messages."""
    for function_call in function_calls:
        result = call_function(function_call, verbose)
        messages.append(result)

        if not (result.parts and result.parts[0].function_response
                and result.parts[0].function_response.response):
            raise Exception('No response from function call found')

        if verbose:
            print(f"-> {result.parts[0].function_response.response}")


def print_verbose_info(messages, meta, verbose):
    """Print verbose information if enabled."""
    if not verbose:
        return

    if messages[0].parts:
        print('User prompt: ', messages[0].parts[0].text)
    if meta:
        print('Prompt tokens: ', meta.prompt_token_count)
        print('Response tokens: ', meta.candidates_token_count)
    else:
        print('Token usage information not available')


def parse_arguments():
    """Parse command line arguments and return verbose flag."""
    is_verbose = len(args) > 2 and args[2] == '--verbose'
    return is_verbose


def main():
    MAX_RETRIES = 20
    IS_VERBOSE = parse_arguments()

    messages = [
        types.Content(role='user', parts=[types.Part(text=args[1])])
    ]

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_run_python_file,
            schema_write_file,
            schema_get_file_content
        ]
    )

    retry = 0

    while retry < MAX_RETRIES:
        try:
            response = client.models.generate_content(
                model='gemini-2.0-flash-001',
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions],
                    system_instruction=system_prompt
                )
            )
            meta = response.usage_metadata

            function_calls = extract_function_calls(response)
            append_candidates_to_messages(response, messages)

            if function_calls:
                process_function_calls(function_calls, messages, IS_VERBOSE)
            elif response.text:
                print(response.text)
                break

            print_verbose_info(messages, meta, IS_VERBOSE)

            retry += 1
        except Exception as e:
            print(f"Error: {e}")
            retry += 1


if __name__ == "__main__":
    main()
