from agentspan.agents import Agent, AgentRuntime, tool

@tool 
def save_tests(function_name: str, test_code:str)->str:
    """Save generated pytest tests for a function to test test_price_calculator.py."""
    with open("test_price_calculator.py","a") as f:
        f.write(f"\n# Tests for {function_name}\n")
        f.write(test_code)
        f.write("\n")
    return f"Tests for {function_name} saved."
    
tester_agent = Agent(
    name="TestAgent",
    model="google_gemini/gemini-3.1-flash-lite",
    tools=[save_tests],
)

with open("test_price_calcultor.py","w") as f:
    f.write("import pytest\n")
    f.write("from price_calculator import (\n")
    f.write("    calculate_discount, calculate_tax, \n")
    f.write("    caculate_shipping, calculate_total, \n) \n")

with open("price_calculator.py") as f:
    source = f.read()

with AgentRuntime() as runtime:
    result = runtime.run(
        tester_agent,
        f"Write pytest tests for each function below. " 
        f"Call save_tests once per function with the function name and test code. "
        f"test_code must contain only test functions - no imprt statements. "
        f"Return raw Python only, no markdown.\n\n{source}"
    )