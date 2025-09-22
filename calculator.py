#!/usr/bin/env python3
"""
Simple CLI Calculator

Features:
- Basic operations: add, subtract, multiply, divide
- Input validation for numbers
- Looping menu until user quits
- Operation history
- Graceful handling of division by zero and invalid input

Usage: python calculator.py
"""

import sys


def add(a, b):
    """Return a + b"""
    return a + b


def subtract(a, b):
    """Return a - b"""
    return a - b


def multiply(a, b):
    """Return a * b"""
    return a * b


def divide(a, b):
    """Return a / b. Raises ZeroDivisionError on division by zero."""
    if b == 0:
        raise ZeroDivisionError("Division by zero")
    return a / b


def get_number(prompt):
    """Prompt the user until they enter a valid float. Enter 'q' to cancel and return to the menu."""
    while True:
        s = input(prompt).strip()
        if s.lower() in ("q", "quit", "exit", "c"):
            raise KeyboardInterrupt("cancelled by user")
        try:
            return float(s)
        except ValueError:
            print("Please enter a valid number (or 'q' to cancel).")


def print_menu():
    print("\n=== Simple Calculator ===")
    print("1) Add (+)")
    print("2) Subtract (-)")
    print("3) Multiply (*)")
    print("4) Divide (/)")
    print("h) History")
    print("q) Quit")


def format_num(x):
    """Nicely format numbers: show integers without decimal and trim extra zeros for floats."""
    try:
        if float(x).is_integer():
            return str(int(x))
        return str(round(x, 10)).rstrip("0").rstrip(".")
    except Exception:
        return str(x)


def main():
    history = []

    while True:
        print_menu()
        choice = input("Choose an option: ").strip().lower()

        if choice in ("q", "quit", "exit"):
            print("Goodbye!")
            break

        if choice in ("h", "history"):
            if not history:
                print("No history yet.")
            else:
                print("\n-- History --")
                for i, entry in enumerate(history, 1):
                    print(f"{i}. {entry}")
            continue

        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice. Choose 1-4, 'h' for history, or 'q' to quit.")
            continue

        # get operands
        try:
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")
        except KeyboardInterrupt:
            print("\nInput cancelled. Returning to menu.")
            continue

        try:
            ops = {
                "1": ("+", add),
                "2": ("-", subtract),
                "3": ("*", multiply),
                "4": ("/", divide),
            }
            sym, func = ops[choice]
            result = func(a, b)
            expr = f"{format_num(a)} {sym} {format_num(b)} = {format_num(result)}"
            print(expr)
            history.append(expr)
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed.")
        except Exception as e:
            print("An unexpected error occurred:", e)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted. Exiting...")
        sys.exit(0)
