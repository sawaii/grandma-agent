#!/usr/bin/env python3
"""
Grandma Mohini Demo
This script demonstrates the capabilities of Grandma Mohini without requiring user interaction.
It showcases stories, recipes, proverbs, home remedies, and wisdom.
"""
import os
import time
from simple_grandma import GrandmaMohini
from dotenv import load_dotenv

def print_separator():
    """Print a separator line"""
    print("\n" + "=" * 80 + "\n")

def demo_grandma_mohini():
    """Demonstrate Grandma Mohini's capabilities"""
    # Load environment variables from .env file
    load_dotenv()
    
    # Check if OpenAI API key is available
    if not os.getenv("OPENAI_API_KEY"):
        print("\n⚠️  WARNING: OPENAI_API_KEY not found in environment variables.")
        print("This demo requires an OpenAI API key to function.")
        api_key = input("Enter your OpenAI API key to continue with the demo: ")
        if api_key:
            os.environ["OPENAI_API_KEY"] = api_key
            with open('.env', 'w') as f:
                f.write(f"OPENAI_API_KEY={api_key}\n")
            print("✅ API key saved to .env file.")
        else:
            print("❌ No API key provided. Cannot run the demo.")
            return
    
    print("\n🧓 Grandma Mohini Capabilities Demo")
    print("This demo will showcase Grandma Mohini's different abilities.\n")
    
    # Initialize Grandma Mohini
    print("Initializing Grandma Mohini...")
    grandma = GrandmaMohini()
    
    # Demo: General conversation
    print_separator()
    print("1️⃣ GENERAL CONVERSATION")
    print("Asking: 'नमस्ते दादी, कैसी हो आप?' (Hello grandma, how are you?)")
    response = grandma.generate_response("नमस्ते दादी, कैसी हो आप?")
    print(f"\nदादी मोहिनी (Grandma Mohini): {response}")
    time.sleep(1)
    
    # Demo: Story
    print_separator()
    print("2️⃣ STORYTELLING")
    print("Asking: 'दादी, मुझे एक कहानी सुनाओ' (Grandma, tell me a story)")
    response = grandma.generate_response("दादी, मुझे एक कहानी सुनाओ")
    print(f"\nदादी मोहिनी (Grandma Mohini): {response}")
    time.sleep(1)
    
    # Demo: Recipe
    print_separator()
    print("3️⃣ COOKING RECIPE")
    print("Asking: 'आलू गोभी कैसे बनाते हैं?' (How to make Aloo Gobi?)")
    response = grandma.generate_response("आलू गोभी कैसे बनाते हैं?")
    print(f"\nदादी मोहिनी (Grandma Mohini): {response}")
    time.sleep(1)
    
    # Demo: Proverb
    print_separator()
    print("4️⃣ PROVERB SHARING")
    print("Asking: 'कोई कहावत सुनाओ' (Tell me a proverb)")
    response = grandma.generate_response("कोई कहावत सुनाओ")
    print(f"\nदादी मोहिनी (Grandma Mohini): {response}")
    time.sleep(1)
    
    # Demo: Home remedy
    print_separator()
    print("5️⃣ HOME REMEDY")
    print("Asking: 'सर्दी के लिए कोई उपचार बताओ' (Tell me a remedy for cold)")
    response = grandma.generate_response("सर्दी के लिए कोई उपचार बताओ")
    print(f"\nदादी मोहिनी (Grandma Mohini): {response}")
    time.sleep(1)
    
    # Demo: Wisdom
    print_separator()
    print("6️⃣ LIFE WISDOM")
    print("Asking: 'जीवन के बारे में कोई सलाह दो' (Give some life advice)")
    response = grandma.generate_response("जीवन के बारे में कोई सलाह दो")
    print(f"\nदादी मोहिनी (Grandma Mohini): {response}")
    
    # Conclusion
    print_separator()
    print("✨ DEMO COMPLETE")
    print("You've seen Grandma Mohini's capabilities in action!")
    print("To interact with her directly, run: python simple_grandma.py")
    print_separator()

if __name__ == "__main__":
    demo_grandma_mohini() 