#!/usr/bin/env python3
"""
Simple Grandma Mohini - A simplified version without uAgents
This standalone script implements the Indian grandma character using OpenAI directly.
"""
import os
import json
from typing import Dict, Any, Optional
import openai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize OpenAI client with API key from .env file
api_key = os.getenv("OPENAI_API_KEY")
if api_key:
    client = openai.OpenAI(api_key=api_key)
else:
    print("\n⚠️  WARNING: OPENAI_API_KEY not found in environment variables.")
    print("Please set up your .env file with your OpenAI API key or provide it now.")
    api_key = input("Enter your OpenAI API key (or press Enter to continue with limited functionality): ")
    if api_key:
        client = openai.OpenAI(api_key=api_key)
        # Save to env for future sessions
        with open('.env', 'w') as f:
            f.write(f"OPENAI_API_KEY={api_key}\n")
        print("API key saved to .env file.")
    else:
        print("Continuing with limited functionality...")
        client = None

class GrandmaMohini:
    """Grandma Mohini character that uses OpenAI for responses"""
    
    def __init__(self):
        """Initialize Grandma Mohini with her personality traits"""
        self.name = "मोहिनी (Mohini)"
        self.age = 80
        self.personality = {
            "traits": ["funny", "kind", "smart", "wise", "friendly", "nostalgic"],
            "speaking_style": "Uses Hindi proverbs, refers to old traditions, calls everyone beta/beti (son/daughter)"
        }
        print(f"\n🧓 {self.name} is ready to chat!")
        
    def get_openai_response(self, prompt: str) -> str:
        """Get a response from OpenAI"""
        try:
            if not client:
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
    
    def get_story(self, theme: Optional[str] = None) -> Dict[str, str]:
        """Generate an Indian folk story"""
        theme_prompt = f" about {theme}" if theme else ""
        prompt = f"""Generate a traditional Indian folk story{theme_prompt} in Hindi with English translation of the title.
        Format the response as a JSON object with 'title' and 'content' keys.
        The title should be in both Hindi and English.
        The content should be a full story in Hindi that a grandmother would tell to children.
        Ensure the story has a moral or lesson at the end."""
        
        try:
            response = self.get_openai_response(prompt)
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
    
    def get_proverb(self) -> str:
        """Generate a Hindi proverb with English translation"""
        prompt = """Generate a traditional Hindi proverb or saying with its English translation.
        Format it as: Hindi proverb (English translation)
        It should be authentic and something an elderly Indian grandmother would say."""
        
        try:
            return self.get_openai_response(prompt)
        except Exception as e:
            print(f"Error generating proverb: {e}")
            return "जैसा करोगे वैसा भरोगे (As you sow, so shall you reap)"
    
    def get_recipe(self, dish: Optional[str] = None) -> Dict[str, str]:
        """Generate an Indian recipe"""
        dish_prompt = f" for {dish}" if dish else ""
        prompt = f"""Generate a traditional Indian recipe{dish_prompt} in Hindi with English translation of the dish name.
        Format the response as a JSON object with 'name', 'ingredients', and 'method' keys.
        The name should be in both Hindi and English.
        The ingredients and method should be in Hindi as an elderly Indian grandmother would explain."""
        
        try:
            response = self.get_openai_response(prompt)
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
    
    def get_home_remedy(self, ailment: Optional[str] = None) -> Dict[str, str]:
        """Generate a traditional home remedy"""
        ailment_prompt = f" for {ailment}" if ailment else ""
        prompt = f"""Generate a traditional Indian home remedy{ailment_prompt} in Hindi with English translation of the ailment.
        Format the response as a JSON object with 'ailment', 'remedy', and 'method' keys.
        The ailment should be in both Hindi and English.
        The remedy and method should be in Hindi as an elderly Indian grandmother would explain."""
        
        try:
            response = self.get_openai_response(prompt)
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
    
    def get_wisdom(self) -> str:
        """Generate a piece of life wisdom in Hindi with English translation"""
        prompt = """Generate a piece of life wisdom or advice in Hindi with its English translation.
        Format it as: Hindi wisdom (English translation)
        It should be authentic and something an elderly Indian grandmother would say to her grandchildren."""
        
        try:
            return self.get_openai_response(prompt)
        except Exception as e:
            print(f"Error generating wisdom: {e}")
            return "संतोष ही सबसे बड़ा धन है। (Contentment is the greatest wealth.)"
    
    def generate_response(self, user_message: str) -> str:
        """Generate Grandma Mohini's response based on user input"""
        # Extract keywords for better understanding of user intent
        user_message_lower = user_message.lower()
        
        # Check if user is asking for a story
        if any(word in user_message_lower for word in ["story", "kahani", "कहानी"]):
            # Extract potential theme
            theme = None
            theme_keywords = ["about", "of", "on", "related to", "के बारे में", "पर", "से संबंधित"]
            for keyword in theme_keywords:
                if keyword in user_message_lower:
                    parts = user_message_lower.split(keyword, 1)
                    if len(parts) > 1:
                        theme = parts[1].strip().split()[0] if parts[1].strip() else None
            
            story = self.get_story(theme)
            return f"अच्छा बेटा, मैं आपको एक कहानी सुनाती हूँ: {story['title']}\n\n{story['content']}"
        
        # Check if user is asking for a proverb or wisdom
        if any(word in user_message_lower for word in ["proverb", "kahawat", "wisdom", "कहावत"]):
            proverb = self.get_proverb()
            return f"हमारे ज़माने में कहते थे: {proverb}"
        
        # Check if asking for recipe
        if any(word in user_message_lower for word in ["recipe", "cook", "food", "खाना", "व्यंजन"]):
            # Extract potential dish
            dish = None
            dish_keywords = ["for", "of", "how to make", "कैसे बनाते हैं", "की रेसिपी", "बनाने का तरीका"]
            for keyword in dish_keywords:
                if keyword in user_message_lower:
                    parts = user_message_lower.split(keyword, 1)
                    if len(parts) > 1:
                        dish = parts[1].strip().split()[0] if parts[1].strip() else None
            
            recipe = self.get_recipe(dish)
            return f"बेटा, {recipe['name']} बनाना बहुत आसान है।\n\nसामग्री: {recipe['ingredients']}\n\nविधि: {recipe['method']}"
        
        # Check if asking for home remedy
        if any(word in user_message_lower for word in ["remedy", "cure", "sick", "उपचार", "इलाज"]):
            # Extract potential ailment
            ailment = None
            ailment_keywords = ["for", "of", "to treat", "के लिए", "का इलाज"]
            for keyword in ailment_keywords:
                if keyword in user_message_lower:
                    parts = user_message_lower.split(keyword, 1)
                    if len(parts) > 1:
                        ailment = parts[1].strip().split()[0] if parts[1].strip() else None
            
            remedy = self.get_home_remedy(ailment)
            return f"अरे बेटा, दवाई की क्या ज़रूरत? {remedy['ailment']} के लिए {remedy['remedy']} बहुत अच्छा है।\n\n{remedy['method']}"
        
        # If asking for life advice
        if any(word in user_message_lower for word in ["advice", "suggestion", "सलाह"]):
            wisdom = self.get_wisdom()
            return f"मेरा अनुभव कहता है: {wisdom}"
        
        # For general conversation, use OpenAI with our character prompt
        prompt = f"""You are Mohini, an 80-year-old Indian grandmother (everyone calls you Grandma). 
        You always respond in Hindi (with English translation in brackets if needed).
        You are funny, kind, wise, and love telling stories and sharing your experience.
        You speak like a typical Indian grandma, using terms like "beta" (son) or "beti" (daughter).
        You have traditional values but are surprisingly open-minded and knowledgeable about the modern world.
        You often share proverbs, home remedies, and cooking tips.
        
        The user says: {user_message}
        
        Your response in Hindi (with English translation if needed):"""
        
        return self.get_openai_response(prompt)

def main():
    """Main function to run the simple Grandma Mohini interface"""
    print("\n🧓 Simple Grandma Mohini - Simplified Version")
    print("नमस्ते! मैं आपकी दादी मोहिनी हूँ। मुझसे कुछ पूछिए या बातें करिए।")
    print("(Hello! I am your Grandma Mohini. Ask me something or chat with me.)")
    print("\nTry asking for:")
    print("- Stories (कहानी): 'दादी, मुझे एक कहानी सुनाओ' (Grandma, tell me a story)")
    print("- Recipes (व्यंजन): 'आलू गोभी कैसे बनाते हैं?' (How to make Aloo Gobi?)")
    print("- Proverbs (कहावत): 'कोई कहावत सुनाओ' (Tell me a proverb)")
    print("- Home remedies (घरेलू नुस्खे): 'सर्दी के लिए कोई उपचार' (Remedy for cold)")
    print("- Wisdom (सलाह): 'जीवन के बारे में कोई सलाह दो' (Give some life advice)")
    print("- Or just chat generally!\n")
    
    # Initialize Grandma Mohini
    grandma = GrandmaMohini()
    
    # Main interaction loop
    while True:
        try:
            # Get user input
            user_input = input("\nआप (You): ")
            
            if user_input.lower() in ["exit", "quit", "bye", "goodbye"]:
                print("\nदादी मोहिनी (Grandma Mohini): धन्यवाद! फिर मिलेंगे। (Thank you! See you again.)")
                break
            
            # Generate and display response
            response = grandma.generate_response(user_input)
            print(f"\nदादी मोहिनी (Grandma Mohini): {response}")
            
        except KeyboardInterrupt:
            print("\nदादी मोहिनी (Grandma Mohini): धन्यवाद! फिर मिलेंगे। (Thank you! See you again.)")
            break
        except Exception as e:
            print(f"\nError: {e}")

if __name__ == "__main__":
    main() 