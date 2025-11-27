# writingwhileloops.py
# Ben Underwood

# This program demonstrates the use of while loops in Python.

def count_up_to_n(n):
    """Counts from 1 to n using a while loop."""
    count = 1
    while count <= n:
        print(count)
        count += 1

def count_up_to_n_from_a_with_step(a, n, step):
    """Counts from a to n using a while loop with a specified step."""
    count = a
    while count <= n:
        print(count)
        count += step

def count_up_to_n_from_a_with_step_on_one_line(a, n, step):
    """Counts from a to n using a while loop with a specified step. Prints all numbers on one line."""
    count = a
    output = ""
    while count <= n:
        output += str(count) + " "
        count += step
    print(output.strip())

def print_lines_of_stars(num_lines):
    """Prints a specified number of lines of stars using a while loop."""
    line_count = 0
    while line_count < num_lines:
        print('*' * 4)  # Print a line of 4 stars
        line_count += 1

def print_string_characters_on_lines(string):
    """Prints characters of a given string on multiple lines using a while loop."""
    line_count = 0
    while line_count < len(string):
        print(string[line_count])
        line_count += 1

def interactive_sort_sum_and_average():
    """Prompts the user for numbers until 0 is entered, then prints sorted numbers, sum, and average."""
    numbers = []
    while True:
        user_input = input("Enter a number (0 to finish): ")
        try:
            number = float(user_input)
        except ValueError:
            print("Please enter a valid number.")
            continue
        if number == 0:
            break
        numbers.append(number)

    if not numbers:
        print("No numbers were entered.")
        return

    numbers.sort()
    total = sum(numbers)
    average = total / len(numbers)

    print("Sorted numbers:", numbers)
    print("Sum:", total)
    print("Average:", average)

def main():
    print("Counting from 1 to 5:")
    count_up_to_n(5)
    
    print("\nCounting from 2 to 11 in steps of 3:")
    count_up_to_n_from_a_with_step(2, 11, 3)

    print("\nCounting from -10 to 0 in steps of 2:")
    count_up_to_n_from_a_with_step_on_one_line(-10, 0, 2)
    
    print("\nPrinting 4 lines of stars:")
    print_lines_of_stars(4)

    print("\nPrinting the string 'CSCI 150' on multiple lines:")
    print_string_characters_on_lines("CSCI 150")

    print("\nEnter numbers to sort, sum, and average (enter 0 when finished):")
    interactive_sort_sum_and_average()

if __name__ == "__main__":
    main()
