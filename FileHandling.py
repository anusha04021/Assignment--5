def read_file():
    file_to_open = "sample.txt"  # The file your program tries to read

    try:
        with open(file_to_open, "r") as file:
            print("Reading file contents:")

            line_number = 1
            for line in file:
                print(f"Line {line_number}: {line.strip()}")
                line_number += 1

    except FileNotFoundError:
        # Show the filename dynamically in the error
        print(f"Error: The '{file_to_open}' was not found.")


read_file()
