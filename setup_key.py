#!/usr/bin/env python3
"""
Utility script to set up OpenAI API key in .env file.
"""
import os
import sys

def setup_openai_key():
    """Set up OpenAI API key in .env file."""
    print("\n🔑 Setting up OpenAI API Key for Grandma Mohini\n")
    
    # Check if .env file exists
    env_exists = os.path.isfile('.env')
    
    # Get API key from command line or input
    if len(sys.argv) > 1:
        api_key = sys.argv[1]
        print("Using API key provided in command line argument.")
    else:
        api_key = input("Enter your OpenAI API key: ")
    
    # Validate API key format (basic check)
    if not api_key.startswith('sk-'):
        print("⚠️ Warning: The API key format doesn't look right. It should start with 'sk-'.")
        confirm = input("Continue anyway? (y/n): ")
        if confirm.lower() != 'y':
            print("Setup cancelled. Please try again with a valid API key.")
            return
    
    # Write to .env file
    with open('.env', 'w') as f:
        f.write(f"# OpenAI API Key for Grandma Mohini\n")
        f.write(f"OPENAI_API_KEY={api_key}\n")
    
    print("\n✅ API key has been saved to .env file.")
    print("You can now run Grandma Mohini with dynamic knowledge generation:")
    print("    python run.py\n")

if __name__ == "__main__":
    setup_openai_key() 