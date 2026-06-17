#Step-1 Set up the tool

from agentspan.agents import Agent, AgentRuntime, tool

@tool 
def get_weather(city: str)->str:
    """Get the current weather for a city"""
    return f"75 degrees and sunny in {city}"

#Step-2 Create the Agent
agent = Agent(
    name="Weatherbot",
    model="google_gemini/gemini-3.1-flash-lite",
    tools=[get_weather],
)

#Step-3 code to run agent
with AgentRuntime() as runtime:
    result = runtime.run(agent, "What's the weather in NYC?")
    result.print_result()