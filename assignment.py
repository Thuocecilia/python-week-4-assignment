
import random

def add_python_assignment(line):
    python_assignment = [
        "Practice list comprehensions.",
        "Review exception handling.",
        "Write a file reader and writer.",
        "Implement a simple calculator.",
        "Learn about Python decorators."
    ]
    return f"{line.strip()} — Python Assignment: {random.choice(python_assignment)}\n"

def main():
    input_filename = input("Enter the name of the file to read: ")

    try:
        with open(input_filename, "r") as infile:
            lines = infile.readlines()
    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist.")
        return
    except IOError:
        print(f"Error: The file '{input_filename}' could not be read.")
        return

    output_filename= "enhanced_python_assignment.txt"
    try:
        with open(output_filename, "w") as outfile:
            for line in lines:
                modified_line=add_python_assignment(line)
                outfile.write(modified_line)
                
        print(f"Modified notes saved to '{output_filename}' successfully!")
    except IOError:
        print(f"Error: Could not write to '{output_filename}'.")

if __name__ == "__main__":
    main()
