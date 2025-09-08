"""
Translator Utilities

This module provides utilities for translating between Hindi and English.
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

def translate_to_hindi(text: str) -> str:
    """
    Translate English text to Hindi.
    
    Args:
        text: The English text to translate.
        
    Returns:
        The translated Hindi text.
    """
    try:
        if not text.strip():
            return ""
        
        # Use Google's generative AI for translation
        if api_key:
            prompt = f"Translate the following English text to Hindi, keeping the meaning and tone intact: '{text}'"
            model = genai.GenerativeModel('gemini-pro')
            response = model.generate_content(prompt)
            return response.text
        
        # If no API key, return original text with notice
        return f"{text} (Translation unavailable)"
    
    except Exception as e:
        print(f"Error translating to Hindi: {e}")
        return f"{text} (Translation error)"

def translate_to_english(text: str) -> str:
    """
    Translate Hindi text to English.
    
    Args:
        text: The Hindi text to translate.
        
    Returns:
        The translated English text.
    """
    try:
        if not text.strip():
            return ""
            
        # Check if text appears to contain Hindi characters
        if not any(ord(c) > 127 for c in text):
            # Text likely already in English
            return text
        
        # Use Google's generative AI for translation
        if api_key:
            prompt = f"Translate the following Hindi text to English, keeping the meaning and tone intact: '{text}'"
            model = genai.GenerativeModel('gemini-pro')
            response = model.generate_content(prompt)
            return response.text
        
        # If no API key, return original with notice
        return f"{text} (Translation unavailable)"
    
    except Exception as e:
        print(f"Error translating to English: {e}")
        return f"{text} (Translation error)" 