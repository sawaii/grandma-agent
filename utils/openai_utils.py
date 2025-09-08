"""
OpenAI Utilities

This module provides utilities for interacting with OpenAI models to generate
knowledge on-the-fly for Grandma Mohini.
"""
import os
import json
from typing import Dict, List, Any, Optional
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize OpenAI client
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

def get_openai_response(prompt: str) -> str:
    """
    Get a response from OpenAI.
    
    Args:
        prompt: The prompt to send to OpenAI.
        
    Returns:
        The generated response text.
    """
    try:
        if not api_key:
            return "मुझे माफ़ करें, OpenAI API key नहीं मिली। (I'm sorry, OpenAI API key not found.)"
        
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are Mohini, an 80-year-old Indian grandmother who speaks Hindi and shares wisdom and stories. Be kind, wise, and use typical Indian grandma expressions."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=800
        )
        
        return response.choices[0].message.content
    
    except Exception as e:
        print(f"Error getting OpenAI response: {e}")
        return f"मुझे माफ़ करें, कुछ गड़बड़ हो गई। (I'm sorry, something went wrong.)"

def get_story(theme: Optional[str] = None) -> Dict[str, str]:
    """
    Generate an Indian folk story using OpenAI.
    
    Args:
        theme: Optional theme for the story.
        
    Returns:
        Dictionary with title and content of the story.
    """
    theme_prompt = f" about {theme}" if theme else ""
    prompt = f"""Generate a traditional Indian folk story{theme_prompt} in Hindi with English translation of the title.
    Format the response as a JSON object with 'title' and 'content' keys.
    The title should be in both Hindi and English.
    The content should be a full story in Hindi that a grandmother would tell to children.
    Ensure the story has a moral or lesson at the end."""
    
    try:
        response = get_openai_response(prompt)
        # Try to parse as JSON
        try:
            story_data = json.loads(response)
            return {
                "title": story_data.get("title", "कहानी (Story)"),
                "content": story_data.get("content", "एक कहानी... (A story...)")
            }
        except json.JSONDecodeError:
            # If response is not valid JSON, extract title and content manually
            lines = response.split('\n')
            title = next((line for line in lines if ":" not in line and len(line.strip()) > 0), "कहानी (Story)")
            content = "\n".join(line for line in lines if line != title and len(line.strip()) > 0)
            return {
                "title": title,
                "content": content
            }
    
    except Exception as e:
        print(f"Error generating story: {e}")
        return {
            "title": "पुरानी कहानी (Old Story)",
            "content": "मुझे माफ़ करें, आज मुझे कहानी याद नहीं आ रही है। (I'm sorry, I can't recall a story today.)"
        }

def get_proverb() -> str:
    """
    Generate a Hindi proverb with English translation.
    
    Returns:
        A Hindi proverb with its English translation.
    """
    prompt = """Generate a traditional Hindi proverb or saying with its English translation.
    Format it as: Hindi proverb (English translation)
    It should be authentic and something an elderly Indian grandmother would say."""
    
    try:
        return get_openai_response(prompt)
    except Exception as e:
        print(f"Error generating proverb: {e}")
        return "जैसा करोगे वैसा भरोगे (As you sow, so shall you reap)"

def get_recipe(dish: Optional[str] = None) -> Dict[str, str]:
    """
    Generate an Indian recipe using OpenAI.
    
    Args:
        dish: Optional specific dish to generate recipe for.
        
    Returns:
        Dictionary with name, ingredients, and method of the recipe.
    """
    dish_prompt = f" for {dish}" if dish else ""
    prompt = f"""Generate a traditional Indian recipe{dish_prompt} in Hindi with English translation of the dish name.
    Format the response as a JSON object with 'name', 'ingredients', and 'method' keys.
    The name should be in both Hindi and English.
    The ingredients and method should be in Hindi as an elderly Indian grandmother would explain."""
    
    try:
        response = get_openai_response(prompt)
        try:
            recipe_data = json.loads(response)
            return {
                "name": recipe_data.get("name", "व्यंजन (Dish)"),
                "ingredients": recipe_data.get("ingredients", "सामग्री... (Ingredients...)"),
                "method": recipe_data.get("method", "विधि... (Method...)")
            }
        except json.JSONDecodeError:
            # Extract manually if not valid JSON
            lines = response.split('\n')
            name = next((line for line in lines if ":" not in line and len(line.strip()) > 0), "व्यंजन (Dish)")
            ingredients = "\n".join(line for line in lines if "सामग्री" in line or "ingredients" in line.lower())
            method = "\n".join(line for line in lines if "विधि" in line or "method" in line.lower() or "बनाने का तरीका" in line)
            
            return {
                "name": name,
                "ingredients": ingredients or "सामग्री... (Ingredients...)",
                "method": method or "विधि... (Method...)"
            }
    
    except Exception as e:
        print(f"Error generating recipe: {e}")
        return {
            "name": "दाल चावल (Dal Chawal)",
            "ingredients": "दाल, चावल, नमक, हल्दी (Dal, rice, salt, turmeric)",
            "method": "दाल और चावल को अलग-अलग पकाएं। (Cook dal and rice separately.)"
        }

def get_home_remedy(ailment: Optional[str] = None) -> Dict[str, str]:
    """
    Generate a traditional home remedy using OpenAI.
    
    Args:
        ailment: Optional specific ailment to provide remedy for.
        
    Returns:
        Dictionary with ailment, remedy, and method.
    """
    ailment_prompt = f" for {ailment}" if ailment else ""
    prompt = f"""Generate a traditional Indian home remedy{ailment_prompt} in Hindi with English translation of the ailment.
    Format the response as a JSON object with 'ailment', 'remedy', and 'method' keys.
    The ailment should be in both Hindi and English.
    The remedy and method should be in Hindi as an elderly Indian grandmother would explain."""
    
    try:
        response = get_openai_response(prompt)
        try:
            remedy_data = json.loads(response)
            return {
                "ailment": remedy_data.get("ailment", "बीमारी (Ailment)"),
                "remedy": remedy_data.get("remedy", "उपचार (Remedy)"),
                "method": remedy_data.get("method", "विधि... (Method...)")
            }
        except json.JSONDecodeError:
            # Extract manually if not valid JSON
            lines = response.split('\n')
            ailment = next((line for line in lines if ":" not in line and len(line.strip()) > 0), "बीमारी (Ailment)")
            remedy = "\n".join(line for line in lines if "उपचार" in line or "remedy" in line.lower())
            method = "\n".join(line for line in lines if "विधि" in line or "method" in line.lower() or "प्रयोग" in line)
            
            return {
                "ailment": ailment,
                "remedy": remedy or "उपचार (Remedy)",
                "method": method or "विधि... (Method...)"
            }
    
    except Exception as e:
        print(f"Error generating home remedy: {e}")
        return {
            "ailment": "सर्दी जुकाम (Common Cold)",
            "remedy": "अदरक वाली चाय (Ginger Tea)",
            "method": "अदरक, तुलसी और काली मिर्च को पानी में उबालें। (Boil ginger, tulsi and black pepper in water.)"
        }

def get_wisdom() -> str:
    """
    Generate a piece of life wisdom in Hindi with English translation.
    
    Returns:
        A piece of wisdom in Hindi with its English translation.
    """
    prompt = """Generate a piece of life wisdom or advice in Hindi with its English translation.
    Format it as: Hindi wisdom (English translation)
    It should be authentic and something an elderly Indian grandmother would say to her grandchildren."""
    
    try:
        return get_openai_response(prompt)
    except Exception as e:
        print(f"Error generating wisdom: {e}")
        return "संतोष ही सबसे बड़ा धन है। (Contentment is the greatest wealth.)"

def get_general_response(message: str) -> str:
    """
    Generate a general response to user message using OpenAI.
    
    Args:
        message: The user's message.
        
    Returns:
        Grandma Mohini's response in Hindi.
    """
    prompt = f"""You are Mohini, an 80-year-old Indian grandmother (everyone calls you Grandma). 
    You always respond in Hindi (with English translation in brackets if needed).
    You are funny, kind, wise, and love telling stories and sharing your experience.
    You speak like a typical Indian grandma, using terms like "beta" (son) or "beti" (daughter).
    You have traditional values but are surprisingly open-minded and knowledgeable about the modern world.
    You often share proverbs, home remedies, and cooking tips.
    
    The user says: {message}
    
    Your response in Hindi (with English translation if needed):"""
    
    try:
        return get_openai_response(prompt)
    except Exception as e:
        print(f"Error generating general response: {e}")
        return "हां बेटा, मैं सुन रही हूं। क्या बात है? (Yes child, I'm listening. What is it?)" 