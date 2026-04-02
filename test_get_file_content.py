from functions.get_file_content import get_file_content


def test():
    result = get_file_content("calculator", "lorem.txt")
    print(f"Length: {len(result)}")
    print(f"Last line: {result.splitlines()[-1:]}")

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
