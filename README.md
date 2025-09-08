# Grandma Mohini AI Agent

An AI agent that simulates an 80-year-old Indian grandmother named Mohini, who shares wisdom, stories, recipes, and home remedies.

## 🌟 Features

- **Multiple Implementations**: Choose between three different agent implementations
  - Simple direct implementation using OpenAI (easiest to run)
  - LangGraph agentic implementation with state management (new!)
  - Original uAgents implementation with multi-agent communication
- **Hinglish Communication**: Grandma speaks in Hinglish (Hindi written in English script), making conversations feel authentic without requiring Hindi fonts
- **Dynamic Knowledge**: Uses OpenAI GPT models to generate authentic content:
  - Traditional Indian stories with morals
  - Authentic Indian recipes with ingredients and instructions
  - Time-tested home remedies for common ailments
  - Proverbs and words of wisdom
- **Fallback Data**: Includes static data files for offline use or API failures
- **Interactive Conversations**: Natural dialogue flow with memory of conversation history

## 🚀 Quick Start

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd grandma-agent
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API key**:
   - Create a `.env` file in the project root
   - Add your OpenAI API key: `OPENAI_API_KEY=your_api_key_here`
   - Or run the setup script: `python setup_key.py`

4. **Run Grandma Mohini**:
   ```bash
   python run.py
   ```
   - You'll be prompted to choose which implementation to use
   - The simple direct implementation is recommended for most users
   - The new LangGraph implementation offers state management and agentic design

## 🧩 Available Implementations

### 1. Simple Direct Implementation (Recommended)
- Uses OpenAI API directly
- Simplest to set up and run
- No additional dependencies beyond OpenAI
- File: `simple_grandma.py`

### 2. LangGraph Agentic Implementation (New!)
- Uses LangGraph for state management
- Implements an agent-based workflow with intent detection
- Offers a more sophisticated architecture with distinct nodes
- Communicates in Hinglish (Hindi written in English script)
- File: `grandma_langgraph.py`

### 3. Original uAgents Implementation
- Uses the uAgents framework for agent communication
- More complex setup with multi-agent system
- Requires additional dependencies and configuration
- Files in `agents/` directory

## 🗣️ Communication Style

Grandma Mohini now has two communication styles available:

1. **Hinglish (New!)**: In the LangGraph implementation, Grandma communicates in Hinglish - Hindi written in English/Latin script. This makes it accessible to everyone without needing to display Hindi fonts.

   Example: "Are beta, kaise ho aap? (How are you, child?)"

2. **Hindi with Translations**: In the original implementations, Grandma speaks in Hindi (देवनागरी script) with English translations.

   Example: "नमस्ते बेटा! (Hello child!)"

## 🧪 Testing and Demo

The repository includes several utility scripts:

- `test_openai.py`: Test your OpenAI API connection
- `demo.py`: Run a non-interactive demo of Grandma Mohini's capabilities
- Both scripts support testing specific categories (stories, recipes, etc.)

## 📁 Project Structure

```
grandma-agent/
├── agents/                  # Original uAgents implementation
├── data/                    # Static fallback data
│   ├── home_remedies.json   # Traditional remedies
│   ├── proverbs.json        # Wisdom and sayings
│   ├── recipes.json         # Indian recipes
│   └── stories.json         # Traditional stories
├── utils/                   # Utility functions
├── .env                     # Environment variables (create this)
├── env.example              # Example environment file
├── grandma_langgraph.py     # New LangGraph implementation
├── README.md                # This documentation
├── requirements.txt         # Dependencies
├── run.py                   # Main entry point
├── setup_key.py             # OpenAI API key setup helper
├── simple_grandma.py        # Simple direct implementation
├── test_openai.py           # OpenAI API test utility
└── demo.py                  # Non-interactive demo
```

## 🔧 Troubleshooting

- **API Key Issues**: Ensure your OpenAI API key is correctly set up in the `.env` file
- **SSL Certificate Errors**: If you encounter SSL issues with the uAgents framework, try the simple implementation instead
- **Module Not Found Errors**: Make sure you've installed all dependencies with `pip install -r requirements.txt`
- **Display Issues with Hindi Text**: Use the new LangGraph implementation which uses Hinglish (Hindi written in English script) instead of Hindi fonts

## 📝 License

[Include license information here]

## 🙏 Acknowledgements

- OpenAI for the GPT models
- LangChain and LangGraph teams for the agent frameworks
- uAgents library by Fetch.ai 