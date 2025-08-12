from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content

def run_file_info(working_directory, directory, label):
    print(f"Result for {label} directory:")
    print(get_files_info(working_directory, directory))
    print()  # optional blank line between cases

def run_file_content(working_directory, file_name):
  print(get_file_content(working_directory, file_name))
  print()

if __name__ == "__main__":
  run_file_content("calculator", "main.py")
  run_file_content("calculator", "pkg/calculator.py")
  run_file_content("calculator", "/bin/cat")  # this should return an error string
  run_file_content("calculator", "pkg/does_not_exist.py")  # this should return an error string
