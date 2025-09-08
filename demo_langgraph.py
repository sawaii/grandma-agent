#!/usr/bin/env python3
"""
Demonstration script for Grandma Mohini LangGraph implementation
Shows capabilities without requiring user interaction
"""

import os
import time
from dotenv import load_dotenv
from langchain.schema import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph

# Import grandma implementation
try:
    from grandma_langgraph import MOHINI_CHARACTER_PROMPT, GrandmaState, create_grandma_graph
except ImportError:
    print("❌ Error: Could not import from grandma_langgraph.py")
    print("Please make sure the file exists and is properly set up.")
    exit(1)

# Load environment variables
load_dotenv()

# Check for API key
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("\n⚠️  WARNING: OPENAI_API_KEY not found in environment variables.")
    print("Please set up your .env file with your OpenAI API key or provide it now.")
    api_key = input("Enter your OpenAI API key: ")
    if api_key:
        os.environ["OPENAI_API_KEY"] = api_key
    else:
        print("❌ No API key provided. Exiting.")
        exit(1)

def run_demo(category=None):
    """Run a demonstration of Grandma Mohini's capabilities."""
    
    # Print header
    print("\n" + "="*60)
    print("🧓 Grandma Mohini LangGraph Demo")
    print("="*60)
    print("Demonstrating Grandma Mohini's capabilities using LangGraph.")
    print("Note: This is a non-interactive demo.\n")
    
    # Create the graph
    graph = create_grandma_graph()
    
    # Prepare demo queries
    demo_queries = {
        "greeting": "Namaste dadi, kaise ho aap?",
        "story": "Dadi, mujhe ek kahani sunao panchatantra ki",
        "recipe": "Butter chicken kaise banate hain?",
        "proverb": "Koi purani kahawat sunao",
        "remedy": "Sardi ke liye koi gharelu nuskha batao",
        "wisdom": "Zindagi mein safalta pane ka raaz kya hai?"
    }
    
    # If category is specified, only run that one
    if category and category in demo_queries:
        categories = [category]
    else:
        categories = list(demo_queries.keys())
    
    # Run the demo for each category
    for category in categories:
        print(f"\n📌 DEMO: {category.upper()}")
        print("-" * 60)
        
        # Get the query
        query = demo_queries[category]
        print(f"User: {query}")
        
        # Initialize state
        initial_state = {
            "query": query,
            "history": [],
            "intent": "",
            "response": ""
        }
        
        # Run the graph
        print("Processing...", end="", flush=True)
        result = graph.invoke(initial_state)
        print("\r" + " " * 12 + "\r", end="")  # Clear the "Processing..." text
        
        # Display the response
        print(f"Dadi Mohini: {result['response']}\n")
        
        # Add a slight delay between categories for readability
        if len(categories) > 1 and category != categories[-1]:
            time.sleep(1)
    
    # Conclusion
    print("="*60)
    print("✅ Demo completed!")
    print("For interactive chat, run: python run.py")
    print("="*60)

if __name__ == "__main__":
    import sys
    
    # Check if a specific category is requested
    category = None
    if len(sys.argv) > 1:
        category = sys.argv[1].lower()
        valid_categories = ["greeting", "story", "recipe", "proverb", "remedy", "wisdom"]
        if category not in valid_categories:
            print(f"Invalid category: {category}")
            print(f"Valid categories: {', '.join(valid_categories)}")
            exit(1)
    
    # Run the demo
    run_demo(category) 