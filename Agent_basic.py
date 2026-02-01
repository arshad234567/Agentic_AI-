from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from dotenv import load_dotenv

load_dotenv()

agent = Agent(
    name="Agent_basic",
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[DuckDuckGoTools()],
    instructions=[
        "You must use web search to get real news.",
        "Use ONLY ONE web search.",
        "Do NOT call multiple tools.",
        "Pick ONE reliable source.",
        "Mention the date and provide the source URL.",
        "Write the final answer in exactly 3 simple lines.",
        "After searching, STOP and answer."
    ],
)

agent.print_response(
    "Find one recent political news article from the USA and summarize it."
)
