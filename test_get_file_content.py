from functions import get_file_content

if __name__ == "__main__":
    test_cases = [
        get_file_content.get_file_content("calculator", "lorem.txt"),
        get_file_content.get_file_content("calculator", "main.py"),
        get_file_content.get_file_content("calculator", "pkg/calculator.py"),
        get_file_content.get_file_content("calculator", "/bin/cat"), # (this should return an error string)
        get_file_content.get_file_content("calculator", "pkg/does_not_exist.py"), # (this should return an error string)
    ]

    for case in test_cases:
        print(case)