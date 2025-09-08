"""
Grandma Mohini Agent Implementation

This module implements an 80-year-old Indian grandmother character
who communicates in Hindi and shares her wisdom and stories.
"""
import json
import os
import random
from typing import Dict, Any, List, Optional
from uagents import Agent, Context, Protocol, Model
from uagents.setup import fund_agent_if_low
from utils.llm_utils import get_llm_response
from utils.translator import translate_to_hindi, translate_to_english
from utils.openai_utils import (
    get_story, get_proverb, get_recipe, 
    get_home_remedy, get_wisdom, get_general_response
)

# Define message models
class UserMessage(Model):
    message: str

class GrandmaResponse(Model):
    response: str

# Create the Grandma Agent
class GrandmaAgent:
    def __init__(self):
        """Initialize the Grandma Mohini agent with her personality and knowledge."""
        self.agent = Agent(
            name="grandma_mohini",
            seed="grandma_mohini_seed_phrase",
            endpoint=["http://127.0.0.1:8000/grandma"],
            port=8000,
        )
        
        # Fund the agent if needed
        fund_agent_if_low(self.agent.wallet.address())
        
        # Set up the protocol
        self._setup_protocol()
        
        # Grandma's properties
        self.name = "मोहिनी (Mohini)"
        self.age = 80
        self.personality = {
            "traits": ["funny", "kind", "smart", "wise", "friendly", "nostalgic"],
            "speaking_style": "Uses Hindi proverbs, refers to old traditions, calls everyone beta/beti (son/daughter)"
        }
        
        print("Grandma Mohini initialized with OpenAI knowledge capabilities.")
    
    def _setup_protocol(self):
        """Set up the communication protocol for the agent."""
        protocol = Protocol("GrandmaConversation")
        
        @protocol.on_message(model=UserMessage)
        async def handle_user_message(ctx: Context, sender: str, msg: UserMessage):
            """Handle incoming messages from users."""
            ctx.logger.info(f"Received message from {sender}: {msg.message}")
            
            # Translate user message to English for processing if needed
            user_msg_english = translate_to_english(msg.message)
            
            # Generate Grandma's response
            response = await self._generate_response(user_msg_english)
            
            # Send back the response
            await ctx.send(sender, GrandmaResponse(response=response))
        
        # Add the protocol to the agent
        self.agent.include(protocol)
    
    async def _generate_response(self, user_message: str) -> str:
        """Generate Grandma Mohini's response based on user input using OpenAI."""
        # Extract keywords for better understanding of user intent
        user_message_lower = user_message.lower()
        
        # Check if user is asking for a story
        if "story" in user_message_lower or "kahani" in user_message_lower or "कहानी" in user_message_lower:
            # Extract potential theme
            theme = None
            theme_keywords = ["about", "of", "on", "related to", "के बारे में", "पर", "से संबंधित"]
            for keyword in theme_keywords:
                if keyword in user_message_lower:
                    parts = user_message_lower.split(keyword, 1)
                    if len(parts) > 1:
                        theme = parts[1].strip().split()[0] if parts[1].strip() else None
            
            story = get_story(theme)
            return f"अच्छा बेटा, मैं आपको एक कहानी सुनाती हूँ: {story['title']}\n\n{story['content']}"
        
        # Check if user is asking for a proverb or wisdom
        if "proverb" in user_message_lower or "kahawat" in user_message_lower or "wisdom" in user_message_lower or "कहावत" in user_message_lower:
            proverb = get_proverb()
            return f"हमारे ज़माने में कहते थे: {proverb}"
        
        # Check if asking for recipe
        if "recipe" in user_message_lower or "cook" in user_message_lower or "food" in user_message_lower or "खाना" in user_message_lower or "व्यंजन" in user_message_lower:
            # Extract potential dish
            dish = None
            dish_keywords = ["for", "of", "how to make", "कैसे बनाते हैं", "की रेसिपी", "बनाने का तरीका"]
            for keyword in dish_keywords:
                if keyword in user_message_lower:
                    parts = user_message_lower.split(keyword, 1)
                    if len(parts) > 1:
                        dish = parts[1].strip().split()[0] if parts[1].strip() else None
            
            recipe = get_recipe(dish)
            return f"बेटा, {recipe['name']} बनाना बहुत आसान है।\n\nसामग्री: {recipe['ingredients']}\n\nविधि: {recipe['method']}"
        
        # Check if asking for home remedy
        if "remedy" in user_message_lower or "cure" in user_message_lower or "sick" in user_message_lower or "उपचार" in user_message_lower or "इलाज" in user_message_lower:
            # Extract potential ailment
            ailment = None
            ailment_keywords = ["for", "of", "to treat", "के लिए", "का इलाज"]
            for keyword in ailment_keywords:
                if keyword in user_message_lower:
                    parts = user_message_lower.split(keyword, 1)
                    if len(parts) > 1:
                        ailment = parts[1].strip().split()[0] if parts[1].strip() else None
            
            remedy = get_home_remedy(ailment)
            return f"अरे बेटा, दवाई की क्या ज़रूरत? {remedy['ailment']} के लिए {remedy['remedy']} बहुत अच्छा है।\n\n{remedy['method']}"
        
        # If asking for life advice
        if "advice" in user_message_lower or "suggestion" in user_message_lower or "सलाह" in user_message_lower:
            wisdom = get_wisdom()
            return f"मेरा अनुभव कहता है: {wisdom}"
        
        # For general conversation, use OpenAI with our character prompt
        return get_general_response(user_message)
    
    @property
    def address(self) -> str:
        """Get the agent's address."""
        return str(self.agent.address)
    
    async def run(self):
        """Run the agent."""
        await self.agent.run() 