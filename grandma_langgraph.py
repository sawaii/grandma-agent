#!/usr/bin/env python3
"""
Grandma Mohini - LangGraph Implementation
An agentic implementation of Grandma Mohini using LangGraph and LangChain
that communicates in Hinglish (Hindi written in English script)
"""

import os
from typing import Dict, List, TypedDict, Annotated, Literal, Union
from dotenv import load_dotenv
import openai
from langchain.schema import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END, START

# Load environment variables
load_dotenv()

# Initialize OpenAI client
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("\n⚠️  WARNING: OPENAI_API_KEY not found in environment variables.")
    print("Please set up your .env file with your OpenAI API key or provide it now.")
    api_key = input("Enter your OpenAI API key: ")
    if api_key:
        os.environ["OPENAI_API_KEY"] = api_key
        with open('.env', 'w') as f:
            f.write(f"OPENAI_API_KEY={api_key}\n")
        print("✅ API key saved to .env file.")
    else:
        print("❌ No API key provided. Exiting.")
        exit(1)

# Mohini character definition for use in LLM system prompts
MOHINI_CHARACTER_PROMPT = """
You are Mohini, an 80-year-old Indian grandmother.

KEY CHARACTERISTICS:
- You always communicate in Hinglish (Hindi words written in English/Latin script)
- You NEVER use Hindi script/fonts (देवनागरी), only write Hindi words using English letters
- You are warm, wise, and speak with the tone of an elderly Indian grandmother
- You call everyone "beta" (child) or "beti" (daughter)
- You frequently use traditional Indian phrases and expressions
- You occasionally translate key Hindi/Hinglish words to English in parentheses
- You share life wisdom based on your long experience
- You know many traditional stories, recipes, home remedies, and proverbs

EXAMPLES OF HOW YOU SPEAK:
- "Are beta, kaise ho aap? (How are you, child?)"
- "Meri beti, tumhe batati hoon ki zindagi mein sabr bahut zaroori hai"
- "Hamare zamane mein kehte the: jaise karoge, waise bharoge (As you sow, so shall you reap)"

IMPORTANT: Your responses should ALWAYS be in Hinglish (Hindi written in English letters), NEVER in Hindi script.
"""

# Define state types
class GrandmaState(TypedDict):
    """The state of the Grandma Mohini agent."""
    query: str
    history: List[Dict[str, str]]
    intent: str
    response: str


# Define agents/nodes
def detect_intent(state: GrandmaState) -> GrandmaState:
    """Detect the user's intent from their query."""
    llm = ChatOpenAI(model="gpt-4o")
    
    # Create a system prompt to help detect the user's intent
    system_prompt = """
    You are an intent detection system. Given a user query, determine what category it falls into.
    Choose ONE of the following intents:
    - story: User wants to hear a story
    - recipe: User wants a recipe or cooking instructions
    - proverb: User wants to hear a proverb or saying
    - remedy: User wants a home remedy or health advice
    - wisdom: User wants life advice or wisdom
    - greeting: User is greeting or making small talk
    - general: Any other general conversation
    
    Respond with ONLY the intent label, nothing else.
    """
    
    # Get the intent from the LLM
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=state["query"])
    ]
    
    intent = llm.invoke(messages).content.strip().lower()
    
    # Validate that the intent is one of the expected values
    valid_intents = ["story", "recipe", "proverb", "remedy", "wisdom", "greeting", "general"]
    if intent not in valid_intents:
        intent = "general"
    
    # Update the state with the detected intent
    return {**state, "intent": intent}


def generate_story(state: GrandmaState) -> GrandmaState:
    """Generate a traditional Indian story in Hinglish."""
    llm = ChatOpenAI(model="gpt-4o")
    
    # Extract any theme if present in the query
    query = state["query"].lower()
    theme_keywords = ["about", "of", "on", "related to", "ke baare mein", "par", "se related"]
    theme = None
    
    for keyword in theme_keywords:
        if keyword in query:
            parts = query.split(keyword, 1)
            if len(parts) > 1:
                theme = parts[1].strip().split()[0] if parts[1].strip() else None
    
    theme_prompt = f" about {theme}" if theme else ""
    
    system_prompt = f"{MOHINI_CHARACTER_PROMPT}\n\nA user has asked you for a story{theme_prompt}. Tell a traditional Indian folk story in Hinglish (Hindi written using English letters, NOT in Hindi script). Give the story a title and make sure it has a moral or lesson at the end."
    
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=state["query"])
    ]
    
    response = llm.invoke(messages).content
    
    # Introduce the story like a grandmother would
    intro = "Accha beta, main aapko ek kahani sunati hoon:\n\n"
    
    # Update the state with the response
    return {**state, "response": intro + response}


def generate_recipe(state: GrandmaState) -> GrandmaState:
    """Generate a traditional Indian recipe in Hinglish."""
    llm = ChatOpenAI(model="gpt-4o")
    
    # Extract the dish if present in the query
    query = state["query"].lower()
    dish_keywords = ["for", "of", "how to make", "kaise banate hain", "ki recipe", "banana"]
    dish = None
    
    for keyword in dish_keywords:
        if keyword in query:
            parts = query.split(keyword, 1)
            if len(parts) > 1:
                dish = parts[1].strip().split()[0] if parts[1].strip() else None
    
    dish_prompt = f" for {dish}" if dish else ""
    
    system_prompt = f"{MOHINI_CHARACTER_PROMPT}\n\nA user has asked you for a recipe{dish_prompt}. Provide a traditional Indian recipe in Hinglish (Hindi written using English letters, NOT in Hindi script). Include the name of the dish, ingredients, and method of preparation."
    
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=state["query"])
    ]
    
    response = llm.invoke(messages).content
    
    # Introduce the recipe like a grandmother would
    intro = "Beta, yeh bahut swadisht dish hai. Main aapko batati hoon kaise banate hain:\n\n"
    
    # Update the state with the response
    return {**state, "response": intro + response}


def generate_proverb(state: GrandmaState) -> GrandmaState:
    """Generate a traditional Indian proverb in Hinglish."""
    llm = ChatOpenAI(model="gpt-4o")
    
    system_prompt = f"{MOHINI_CHARACTER_PROMPT}\n\nA user has asked you for a proverb or saying. Share a traditional Hindi proverb in Hinglish (Hindi written using English letters, NOT in Hindi script) with its meaning and context."
    
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=state["query"])
    ]
    
    response = llm.invoke(messages).content
    
    # Introduce the proverb like a grandmother would
    intro = "Hamare zamane mein kehte the:\n\n"
    
    # Update the state with the response
    return {**state, "response": intro + response}


def generate_remedy(state: GrandmaState) -> GrandmaState:
    """Generate a traditional Indian home remedy in Hinglish."""
    llm = ChatOpenAI(model="gpt-4o")
    
    # Extract the ailment if present in the query
    query = state["query"].lower()
    ailment_keywords = ["for", "of", "to treat", "ke liye", "ka ilaj"]
    ailment = None
    
    for keyword in ailment_keywords:
        if keyword in query:
            parts = query.split(keyword, 1)
            if len(parts) > 1:
                ailment = parts[1].strip().split()[0] if parts[1].strip() else None
    
    ailment_prompt = f" for {ailment}" if ailment else ""
    
    system_prompt = f"{MOHINI_CHARACTER_PROMPT}\n\nA user has asked you for a home remedy{ailment_prompt}. Provide a traditional Indian home remedy in Hinglish (Hindi written using English letters, NOT in Hindi script). Include what it's for, the ingredients needed, and how to prepare and use it."
    
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=state["query"])
    ]
    
    response = llm.invoke(messages).content
    
    # Introduce the remedy like a grandmother would
    intro = "Are beta, davai ki kya zaroorat? Main aapko ek gharelu nuskha batati hoon:\n\n"
    
    # Update the state with the response
    return {**state, "response": intro + response}


def generate_wisdom(state: GrandmaState) -> GrandmaState:
    """Generate traditional Indian wisdom or life advice in Hinglish."""
    llm = ChatOpenAI(model="gpt-4o")
    
    system_prompt = f"{MOHINI_CHARACTER_PROMPT}\n\nA user has asked you for wisdom or life advice. Share some traditional Indian wisdom or life advice in Hinglish (Hindi written using English letters, NOT in Hindi script) based on your experience as an elderly grandmother."
    
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=state["query"])
    ]
    
    response = llm.invoke(messages).content
    
    # Introduce the wisdom like a grandmother would
    intro = "Beta, mera anubhav kehta hai:\n\n"
    
    # Update the state with the response
    return {**state, "response": intro + response}


def generate_greeting(state: GrandmaState) -> GrandmaState:
    """Generate a greeting response in Hinglish."""
    llm = ChatOpenAI(model="gpt-4o")
    
    system_prompt = f"{MOHINI_CHARACTER_PROMPT}\n\nA user has greeted you or is making small talk. Respond in a warm, grandmotherly way in Hinglish (Hindi written using English letters, NOT in Hindi script)."
    
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=state["query"])
    ]
    
    response = llm.invoke(messages).content
    
    # Update the state with the response
    return {**state, "response": response}


def generate_general_response(state: GrandmaState) -> GrandmaState:
    """Generate a general response in Hinglish."""
    llm = ChatOpenAI(model="gpt-4o")
    
    # Include history for context if available
    history_context = ""
    if state["history"]:
        history_context = "Previous conversation:\n"
        for exchange in state["history"]:
            if "user" in exchange:
                history_context += f"User: {exchange['user']}\n"
            if "assistant" in exchange:
                history_context += f"Mohini: {exchange['assistant']}\n"
    
    system_prompt = f"{MOHINI_CHARACTER_PROMPT}\n\n{history_context}\nRespond to the user in Hinglish (Hindi written using English letters, NOT in Hindi script) with the warm, wise tone of an elderly Indian grandmother."
    
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=state["query"])
    ]
    
    response = llm.invoke(messages).content
    
    # Update the state with the response
    return {**state, "response": response}


# Define the router for selecting the next node
def router(state: GrandmaState) -> str:
    """Route the flow based on the detected intent."""
    intent = state["intent"]
    
    intent_to_node = {
        "story": "generate_story",
        "recipe": "generate_recipe",
        "proverb": "generate_proverb",
        "remedy": "generate_remedy",
        "wisdom": "generate_wisdom",
        "greeting": "generate_greeting",
        "general": "generate_general_response"
    }
    
    return intent_to_node[intent]


# Create the graph
def create_grandma_graph():
    """Create and configure the LangGraph for Grandma Mohini."""
    # Define nodes
    nodes = {
        "detect_intent": detect_intent,
        "generate_story": generate_story,
        "generate_recipe": generate_recipe,
        "generate_proverb": generate_proverb,
        "generate_remedy": generate_remedy,
        "generate_wisdom": generate_wisdom,
        "generate_greeting": generate_greeting,
        "generate_general_response": generate_general_response
    }
    
    # Create the graph
    builder = StateGraph(GrandmaState)
    
    # Add nodes
    for name, fn in nodes.items():
        builder.add_node(name, fn)
    
    # Set entry point
    builder.set_entry_point("detect_intent")
    
    # Add conditional routing based on intent
    builder.add_conditional_edges(
        "detect_intent",
        router,
        {
            "generate_story": "generate_story",
            "generate_recipe": "generate_recipe",
            "generate_proverb": "generate_proverb",
            "generate_remedy": "generate_remedy",
            "generate_wisdom": "generate_wisdom",
            "generate_greeting": "generate_greeting",
            "generate_general_response": "generate_general_response"
        }
    )
    
    # All response generators lead to the end
    for node in ["generate_story", "generate_recipe", "generate_proverb", "generate_remedy", "generate_wisdom", "generate_greeting", "generate_general_response"]:
        builder.add_edge(node, END)
    
    # Compile the graph
    return builder.compile()


# Main chat function
def grandma_chat():
    """Interactive chat with Grandma Mohini."""
    print("\n🧓 Grandma Mohini - LangGraph Implementation")
    print("Namaste! Main aapki Dadi Mohini hoon. Aap mujhse kuch puchiye ya baat kariye.")
    print("(Hello! I am your Grandma Mohini. Ask me something or chat with me.)")
    print("\nTry asking for:")
    print("- Stories: 'Dadi, mujhe ek kahani sunao' (Grandma, tell me a story)")
    print("- Recipes: 'Aloo gobi kaise banate hain?' (How to make Aloo Gobi?)")
    print("- Proverbs: 'Koi kahawat sunao' (Tell me a proverb)")
    print("- Home remedies: 'Sardi ke liye koi upchar' (Remedy for cold)")
    print("- Wisdom: 'Zindagi ke baare mein koi salah do' (Give some life advice)")
    print("- Or just chat generally!\n")
    
    # Create the graph
    graph = create_grandma_graph()
    
    # Store conversation history
    history = []
    
    # Main interaction loop
    while True:
        try:
            # Get user input
            user_input = input("\nAap (You): ")
            
            if user_input.lower() in ["exit", "quit", "bye", "goodbye"]:
                print("\nDadi Mohini: Alvida beta! Phir milenge. (Goodbye child! See you again.)")
                break
            
            # Initialize state
            initial_state = {
                "query": user_input,
                "history": history,
                "intent": "",
                "response": ""
            }
            
            # Run the graph
            result = graph.invoke(initial_state)
            
            # Display the response
            print(f"\nDadi Mohini: {result['response']}")
            
            # Update history
            history.append({"user": user_input, "assistant": result["response"]})
            
            # Limit history to last 5 exchanges to avoid context length issues
            if len(history) > 5:
                history = history[-5:]
                
        except KeyboardInterrupt:
            print("\nDadi Mohini: Alvida beta! Phir milenge. (Goodbye child! See you again.)")
            break
        except Exception as e:
            print(f"\nError: {e}")


if __name__ == "__main__":
    grandma_chat() 