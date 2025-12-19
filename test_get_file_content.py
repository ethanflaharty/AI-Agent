from functions.get_file_content import get_file_content
from config import MAX_CHARS

def test():
    result = get_file_content("calculator", "lorem.txt")
    print(result)

    assert len(result) >= MAX_CHARS

    excepted_suffix = f'[...File "lorem.txt" truncated at {MAX_CHARS} characters]'
    assert result.endswith(excepted_suffix)

    result = get_file_content("calculator", "main.py")
    print(result)

    result = get_file_content("calculator", "pkg/calculator.py")
    print(result)

    result = get_file_content("calculator", "/bin/cat")
    print(result)

    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print(result)

if __name__ == "__main__":
    test()