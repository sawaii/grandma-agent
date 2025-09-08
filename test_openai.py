#!/usr/bin/env python3
"""
Test OpenAI Integration
A simple script to test that your OpenAI API key is working correctly.
"""
import os
import openai
from dotenv import load_dotenv

def test_openai_integration():
    """Test the OpenAI API key and integration"""
    # Load environment variables from .env file
    load_dotenv()
    
    # Get API key from environment or prompt user
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("\n⚠️  WARNING: OPENAI_API_KEY not found in environment variables.")
        api_key = input("Enter your OpenAI API key to test the integration: ")
        if not api_key:
            print("❌ No API key provided. Exiting.")
            return False
    
    try:
        # Initialize OpenAI client
        client = openai.OpenAI(api_key=api_key)
        
        # Make a simple test request
        print("\n🔄 Testing OpenAI integration...")
        response = client.chat.completions.create(
            model="gpt-4o",  # You can change this to a different model if needed
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Say 'The OpenAI API is working correctly!' in Hindi and then in English."}
            ],
            max_tokens=60
        )
        
        # Print the response
        print("\n✅ Test successful! Response from OpenAI:")
        print("-" * 50)
        print(response.choices[0].message.content.strip())
        print("-" * 50)
        
        # Save API key to .env if it's not already there
        if not os.getenv("OPENAI_API_KEY"):
            with open('.env', 'w') as f:
                f.write(f"OPENAI_API_KEY={api_key}\n")
            print("\n✅ API key saved to .env file for future use.")
        
        return True
    
    except Exception as e:
        print(f"\n❌ Error testing OpenAI integration: {e}")
        print("\nPlease check that:")
        print("  1. Your API key is correct")
        print("  2. You have sufficient credits in your OpenAI account")
        print("  3. You have internet connectivity")
        return False

if __name__ == "__main__":
    print("\n🔑 OpenAI API Integration Test")
    success = test_openai_integration()
    
    if success:
        print("\n✨ Everything is working correctly! You can now run:")
        print("   - python simple_grandma.py (recommended)")
        print("   - python run.py (original uAgents version)")
    else:
        print("\n⚠️ OpenAI integration test failed. Please fix the issues before running the Grandma Mohini agent.") 