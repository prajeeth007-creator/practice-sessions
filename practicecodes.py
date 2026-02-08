def check_even_odd(number):
    """Check if a number is even or odd."""
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"


# Example usage
num = int(input("Enter a number: "))
print(f"{num} is {check_even_odd(num)}")