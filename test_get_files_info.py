from functions import get_files_info

if __name__ == "__main__":
    test_cases=[
        get_files_info.get_files_info("calculator", "."),
        get_files_info.get_files_info("calculator", "pkg"),
        get_files_info.get_files_info("calculator", "/bin"),
        get_files_info.get_files_info("calculator", "../"),
    ]

    for case in test_cases:
        print(case)