# src/calculator_app/main.py

import os
#import pytest
from src.calculator_app.operations import add, subtract, multiply, divide

def calculator():
    print("Welcome to Mini Calculator!\n")

    while True:
        

        print("\nChoose operation:")
        print("1: Add")
        print("2: Subtract")
        print("3: Multiply")
        print("4: Divide")
        print("5: Exit")

        choice = input("Enter choice (1/2/3/4/5): ")
        
        if choice == "5":
            print("Exiting calculator...\n")
            break
        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
        except ValueError:
            print("Please enter valid numbers!\n")
            continue
        if choice == "1":
            print(f"Result: {add(a, b)}\n")
        elif choice == "2":
            print(f"Result: {subtract(a, b)}\n")
        elif choice == "3":
            print(f"Result: {multiply(a, b)}\n")
        elif choice == "4":
            try:
                print(f"Result: {divide(a, b)}\n")
            except ValueError as e:
                print(f"Error: {e}\n")
        
        else:
            print("Invalid choice! Please try again.\n")


def run_tests():
    print("Running automated tests...")

    # Absolute path to test_operations.py
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    test_file_path = os.path.join(project_root, "tests", "test_operations.py")

    # Run pytest programmatically
    result = pytest.main([test_file_path, "-q", "--tb=short"])
    if result == 0:
        print("All tests passed! ✅")
    else:
        print("Some tests failed! ❌")


if __name__ == "__main__":
    calculator()
    run_tests()
