#!/usr/bin/env python3
"""
Grandma Mohini Runner Script
Allows users to choose between different implementations
"""

import os
import sys
import importlib.util
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed."""
    missing_packages = []
    
    # Check for required packages
    try:
        import dotenv
    except ImportError:
        missing_packages.append("python-dotenv")
    
    try:
        import openai
    except ImportError:
        missing_packages.append("openai")
    
    # Return list of missing packages
    return missing_packages

def check_api_key():
    """Check if OpenAI API key is set."""
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv("OPENAI_API_KEY")
    return api_key is not None

def main():
    """Main function to start Grandma Mohini."""
    # Check dependencies
    missing_packages = check_dependencies()
    if missing_packages:
        print("\n⚠️  Missing dependencies detected!")
        print("Please install the following packages:")
        for package in missing_packages:
            print(f"  - {package}")
        print("\nInstall with: pip install " + " ".join(missing_packages))
        return
    
    # Check for API key
    if not check_api_key():
        print("\n⚠️  OpenAI API key not found!")
        print("Please set up your API key before continuing.")
        setup_key = input("Would you like to set up your API key now? (y/n): ")
        if setup_key.lower() == 'y':
            # Check if setup_key.py exists
            if os.path.exists('setup_key.py'):
                import setup_key
                setup_key.main()
            else:
                api_key = input("Enter your OpenAI API key: ")
                if api_key:
                    with open('.env', 'w') as f:
                        f.write(f"OPENAI_API_KEY={api_key}\n")
                    print("✅ API key saved to .env file.")
                else:
                    print("❌ No API key provided. Exiting.")
                    return
        else:
            print("❌ API key is required to run Grandma Mohini. Exiting.")
            return
    
    # Check available implementations
    implementations = []
    
    # Check for simple implementation
    if os.path.exists('simple_grandma.py'):
        implementations.append(("simple", "Simple Direct Implementation (Recommended)"))
    
    # Check for LangGraph implementation
    if os.path.exists('grandma_langgraph.py'):
        implementations.append(("langgraph", "LangGraph Agentic Implementation (New)"))
        
        # Also check if demo script exists
        if os.path.exists('demo_langgraph.py'):
            implementations.append(("langgraph_demo", "LangGraph Demo (Non-interactive)"))
    
    # Check for original uAgents implementation
    agents_dir = Path("agents")
    if agents_dir.exists() and (agents_dir / "mohini_agent.py").exists():
        implementations.append(("uagents", "Original uAgents Implementation"))
    
    # If no implementations found
    if not implementations:
        print("\n❌ Error: No implementation files found!")
        print("Please make sure you have at least one implementation available.")
        return
    
    # If only one implementation, use it directly
    if len(implementations) == 1:
        implementation = implementations[0][0]
    else:
        # Ask user to choose implementation
        print("\n🧓 Grandma Mohini - Choose Implementation")
        for i, (key, name) in enumerate(implementations, 1):
            print(f"{i}. {name}")
        
        choice = input("\nEnter your choice (number): ")
        try:
            choice = int(choice)
            if choice < 1 or choice > len(implementations):
                raise ValueError
            implementation = implementations[choice-1][0]
        except (ValueError, IndexError):
            print("❌ Invalid choice. Exiting.")
            return
    
    # Run the selected implementation
    if implementation == "simple":
        import simple_grandma
        simple_grandma.run_chat()
    elif implementation == "langgraph":
        import grandma_langgraph
        grandma_langgraph.grandma_chat()
    elif implementation == "langgraph_demo":
        import demo_langgraph
        # Ask which demo category to run
        print("\n🧓 Grandma Mohini - LangGraph Demo")
        print("Choose a demo category:")
        categories = ["greeting", "story", "recipe", "proverb", "remedy", "wisdom", "all"]
        for i, category in enumerate(categories, 1):
            print(f"{i}. {category.capitalize()}")
        
        choice = input("\nEnter your choice (number): ")
        try:
            choice = int(choice)
            if choice < 1 or choice > len(categories):
                raise ValueError
            category = categories[choice-1]
            # Run all categories if "all" is selected
            if category == "all":
                demo_langgraph.run_demo()
            else:
                demo_langgraph.run_demo(category)
        except (ValueError, IndexError):
            print("❌ Invalid choice. Running all demos.")
            demo_langgraph.run_demo()
    elif implementation == "uagents":
        # We need to run the uAgents implementation differently
        try:
            from agents.mohini_agent import run_agent
            run_agent()
        except Exception as e:
            print(f"\n❌ Error running uAgents implementation: {e}")
            print("The uAgents implementation may require additional setup.")
            print("Try running: python -m agents.mohini_agent")
    else:
        print(f"\n❌ Unknown implementation: {implementation}")

if __name__ == "__main__":
    main() 