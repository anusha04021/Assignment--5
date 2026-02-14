def write_and_read_file():
    # 1. Take user input and write to output.txt
    user_input = input("Enter some text to write to the file: ")
    print("Data successfully written to output.txt")

    with open("output.txt", "w") as file:
        file.write(user_input + "\n")

    # 2. Append additional data to the same file
    additional_input = input("Enter additional text to append: ")
    print("Data successfully appended")

    with open("output.txt", "a") as file:
        file.write(additional_input + "\n")

    # 3. Read and display the final content of the file
    print("\nFinal content of the file:")
    with open("output.txt", "r") as file:
        content = file.read()
        print(content)


# Call the function
write_and_read_file()
