filename = input("Enter the filename: ")

try:
    with open(filename, 'r') as file:
        lines = file.readlines()
        if len(lines) == 0:
            print("File is empty!")
        else:
            print(f"Total number of lines in file: {len(lines)}")         
except FileNotFoundError:
    print("File does not exist!")
finally:
    print("Operation complete!")