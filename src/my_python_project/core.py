"""Core functionality for my-python-project."""

from typing import Optional
from agents import Agent, Runner

def hello_world(name: Optional[str] = None) -> str:
    """
    Generate a greeting message.
    
    Args:
        name: Optional name to include in the greeting.
        
    Returns:
        A greeting message string.
    """
    if name:
        return f"Hello, {name}! Welcome to my-python-project!"
    return "Hello from my-python-project!"


def add_numbers(a: int, b: int) -> int:
    """
    Add two numbers together.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        The sum of a and b
    """
    return a + b


def runAgent() -> None:
    """Run the agent with a simple task."""
    agent = Agent(name="SimpleAgent", instructions="You are a helpful assistant.")
    result = Runner.run_sync(agent, "Add two numbers together: 5 and 10.")
    
    # Example task
    #result = runner.run_task(add_numbers, 5, 10)
    print(f"Result of adding 5 and 10: {result}")

def main() -> None:
    """Main entry point for the application."""
    # print(hello_world())
    # print(f"2 + 3 = {add_numbers(2, 3)}")
    runAgent()

if __name__ == "__main__":
    main()
