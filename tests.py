from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

def run_file_info(working_directory, directory, label):
    print(f"Result for {label} directory:")
    print(get_files_info(working_directory, directory))
    print()  # optional blank line between cases

def run_file_content(working_directory, file_name):
  print(get_file_content(working_directory, file_name))
  print()

def run_write_file(working_directory, file_name, content):
  print(write_file(working_directory, file_name, content))
  print()

if __name__ == "__main__":
  # run_file_content("calculator", "main.py")
  # run_file_content("calculator", "pkg/calculator.py")
  # run_file_content("calculator", "/bin/cat")  # this should return an error string
  # run_file_content("calculator", "pkg/does_not_exist.py")  # this should return an error string
  # run_write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
  # run_write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
  # run_write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
  print(run_python_file("calculator", "main.py"))
  print(run_python_file("calculator", "main.py", ["3 + 5"]))
  print(run_python_file("calculator", "tests.py"))
  print(run_python_file("calculator", "../main.py"))
  print(run_python_file("calculator", "nonexistent.py"))
