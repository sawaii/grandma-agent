"""
LLM Utilities

This module provides utilities for interacting with language models.
"""
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure the generative AI with API key
api_key = os.getenv("GOOGLE_API_KEY")
if api_key:
    genai.configure(api_key=api_key)
else:
    print("Warning: GOOGLE_API_KEY not found in environment variables.")

def get_llm_response(prompt: str) -> str:
    """
    Get a response from the language model.
    
    Args:
        prompt: The prompt to send to the LLM.
        
    Returns:
        The generated response text.
    """
    try:
        # If API key is available, use Google's Gemini model
        if api_key:
            model = genai.GenerativeModel('gemini-pro')
            response = model.generate_content(prompt)
            return response.text
        
        # Fallback response if no API key is available
        return "मुझे माफ़ करें, मैं अभी जवाब नहीं दे सकती। (I'm sorry, I cannot provide an answer right now.)"
    
    except Exception as e:
        print(f"Error getting LLM response: {e}")
        return "मुझे माफ़ करें, कुछ गड़बड़ हो गई। (I'm sorry, something went wrong.)" 