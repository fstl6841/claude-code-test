"""
Simple Python script to demonstrate basic functionality.
"""


def greet(name: str) -> str:
    """Return a greeting message for the given name."""
    return f"Hello, {name}! Welcome to Claude Code Test."


def add_numbers(a: int, b: int) -> int:
    """Add two numbers and return the result."""
    return a + b


def main() -> None:
    """Main entry point for the application."""
    print(greet("World"))
    
    result = add_numbers(5, 3)
    print(f"5 + 3 = {result}")


if __name__ == "__main__":
    main()
