#!/usr/bin/env python3
"""
Simple Calculator Application
A command-line calculator for basic arithmetic operations.
"""


def add(a, b):
    """
    Add two integers.
    
    Args:
        a (int): First integer
        b (int): Second integer
    
    Returns:
        int: The sum of a and b
    """
    return a + b


def multiply(a, b):

    return a * b

def main():
    """Main entry point for the calculator application."""
    print("Welcome to the Simple Calculator!")
    print("-" * 40)
    
    try:
        # Get user input
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        
        # Perform addition
        result = add(num1, num2)
        result2 = multiply(num1, num2)
        print("-" * 40)
        print(f"{num1} + {num2} = {result}")
        print(f"{num1} * {num2} = {result2}")
        
    except ValueError:
        print("Error: Please enter valid integers.")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
