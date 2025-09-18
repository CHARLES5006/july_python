# This Python script generates a multiplication table for a given number.

def generate_multiplication_table():
    """
    Prompts the user for a number and prints its multiplication table
    up to a specified range (e.g., 12).
    """
    print("--- Multiplication Table Generator ---")

    # Input validation loop to ensure a valid integer is entered
    while True:
        try:
            number_str = input("Enter a number to generate its multiplication table: ")
            number = int(number_str)
            break # Exit loop if input is a valid integer
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    # Define the range for the multiplication table
    # You can change this value if you want the table to go further or shorter.
    table_range = 12

    print(f"\nMultiplication Table for {number}:")
    print("-" * 30)

    # Use a for loop to iterate from 1 up to the table_range (inclusive)
    for i in range(1, table_range + 1):
        result = number * i
        # Print each line of the multiplication table
        # f-strings are used for easy formatting
        print(f"{number} x {i:2} = {result}") # :2 formats 'i' to take at least 2 spaces for alignment

    print("-" * 30)
    print("Table generation complete.")

# To run the multiplication table generator, simply call the function:
if __name__ == "__main__":
    generate_multiplication_table()
