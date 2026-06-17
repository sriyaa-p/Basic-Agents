import time
from agentspan.agents import Agent, AgentHandle, AgentRuntime, tool

EXECUTION_ID = ""

@tool 
def save_tests(function_name: str, test_code:str)->str:
    """Save generated pytest tests for a function to test test_price_calculator.py."""
    with open("test_price_calculator.py","r") as f:
        existing = f.read()
    if f"# Tests for {function_name}" in existing:
        return f"Tests for {function_name} already saved - skip."
    with open("test_price_calculator.py","a") as f:
        f.write(f"\n# Tests for {function_name}\n")
        f.write(test_code)
        f.write("\n")
    time.sleep(2)
    return f"Tests for {function_name} saved."

tester_agent = Agent(
    name="TestAgent",
    model="google_gemini/gemini-3.1-flash-lite",
    tools=[save_tests],
)

with AgentRuntime() as runtime:
    if not EXECUTION_ID:
        with open("test_price_calculator.py","w") as f:
            f.write("import pytest\n")
            f.write("from price_calculator import (\n")
            f.write("    calculate_discount, calculate_tax, \
            caculate_shipping, calculate_total, \n) \n")
        
        with open("price_calculator.py") as f:
            source = f.read()
        
        handle = runtime.start(
            tester_agent,
            f"Write pytest tests for each function below. "
            f"Call save_tests once per function with the function name and test code. "
            f"test_code must contain only test functions - no imprt statements. "
            f"Return raw Python only, no markdown.\n\n{source}"
        )

        print(f"\n=== Started agent with handle ID: {handle.execution_id} ===\n")
    
    else:
        print(f"\n=== Resuming existing agent run with handle ID: {EXECUTION_ID} ====\n")
        runtime.serve(tester_agent, blocking=False)
        handle=AgentHandle(execution_id=EXECUTION_ID, runtime=runtime)
    
    for event in handle.stream():
        if event.type == "tool_call":
            print(f"-> {event.tool_name}({event.args['function_name']})")
        elif event.type == "tool_result":
            print(f"<- (event.result)")
        elif event.type == "done":
            print("\nResult: {event.output['result']}")
            break