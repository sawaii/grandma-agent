"""
User Agent Implementation

This module implements the user agent that interacts with Grandma Mohini.
It handles user input/output and communicates with the Grandma agent.
"""
import asyncio
from typing import Optional
from uagents import Agent, Context, Protocol, Model
from uagents.setup import fund_agent_if_low
from agents.grandma_agent import UserMessage, GrandmaResponse

class UserAgent:
    def __init__(self, grandma_address: str):
        """Initialize the user agent with connection to Grandma Mohini."""
        self.agent = Agent(
            name="user",
            seed="user_agent_seed_phrase",
            endpoint=["http://127.0.0.1:8001/user"],
            port=8001,
        )
        
        # Fund the agent if needed
        fund_agent_if_low(self.agent.wallet.address())
        
        # Store Grandma's address
        self.grandma_address = grandma_address
        
        # Set up protocol
        self._setup_protocol()
        
        # For storing the latest response from Grandma
        self.latest_response: Optional[str] = None
        self.response_received = asyncio.Event()
    
    def _setup_protocol(self):
        """Set up the communication protocol for the agent."""
        protocol = Protocol("UserConversation")
        
        @protocol.on_message(model=GrandmaResponse)
        async def handle_grandma_response(ctx: Context, sender: str, msg: GrandmaResponse):
            """Handle responses from Grandma Mohini."""
            if sender == self.grandma_address:
                ctx.logger.info(f"Received response from Grandma: {msg.response}")
                self.latest_response = msg.response
                self.response_received.set()
        
        # Add the protocol to the agent
        self.agent.include(protocol)
    
    async def send_message_to_grandma(self, message: str) -> str:
        """Send a message to Grandma and wait for her response."""
        # Reset the event
        self.response_received.clear()
        
        # Send the message
        await self.agent.send(self.grandma_address, UserMessage(message=message))
        
        # Wait for a response with a timeout
        try:
            await asyncio.wait_for(self.response_received.wait(), timeout=30.0)
            return self.latest_response or "No response received from Grandma Mohini."
        except asyncio.TimeoutError:
            return "दादी मोहिनी अभी व्यस्त हैं, कृपया थोड़ी देर बाद प्रयास करें। (Grandma Mohini is busy right now, please try again later.)"
    
    async def run_user_interface(self):
        """Run the user interface for interaction with Grandma Mohini."""
        # Start the agent in the background
        agent_task = asyncio.create_task(self.agent.run())
        
        try:
            # Main interaction loop
            while True:
                # Get user input
                user_input = input("\nआप (You): ")
                
                if user_input.lower() in ["exit", "quit", "bye"]:
                    print("\nधन्यवाद! फिर मिलेंगे। (Thank you! See you again.)")
                    break
                
                # Send to Grandma and get response
                response = await self.send_message_to_grandma(user_input)
                
                # Display response
                print(f"\nदादी मोहिनी (Grandma Mohini): {response}")
        
        finally:
            # Cancel the agent task when done
            agent_task.cancel()
            try:
                await agent_task
            except asyncio.CancelledError:
                pass 