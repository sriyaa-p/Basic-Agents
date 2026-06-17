# Exploring AI Agents with AgentSpan and Gemini

## Overview

This repository documents my exploration of AI agent development using AgentSpan and Google's Gemini models. The project focuses on understanding how agents interact with tools, maintain execution state, and coordinate workflows through the AgentSpan runtime server.

Through this project, I built multiple basic agents from scratch to explore different agentic patterns such as tool usage, automated testing, and resilient execution.

---

## Technologies Used

* Python
* AgentSpan
* Google Gemini API
* uv package manager
* Pytest

---

## Understanding AgentSpan

AgentSpan provides a runtime server that manages agent execution, tool invocation, state management, and workflows.

In this project, the agents communicate with the local AgentSpan server, which orchestrates execution and tracks workflow states.

---

## Agent 1: WeatherBot

### Description

WeatherBot is a simple tool-using agent that answers weather-related queries.

The current implementation uses a hardcoded weather tool:

```python
def get_weather(city: str) -> str:
    return f"75 degrees and sunny in {city}"
```

### Current Limitation

The agent does **not** fetch live weather data.

As future work, I plan to integrate free weather APIs to provide real-time weather information.

### Example

**Input:**

```text
What's the weather in NYC?
```

**Output:**

```text
75 degrees and sunny in NYC
```

![Weather Agent](agent-workflow-ss/weather-agent-ss.png)

---

## Agent 2: Automated Testing Agent

This agent automatically generates and executes tests for pricing functions.

The pricing module includes:

* Discount calculation
* Tax computation
* Shipping cost calculation
* Final order total calculation

Example functions include:

* `calculate_discount()`
* `calculate_tax()`
* `calculate_shipping()`
* `calculate_total()`

This project helped me understand how agents can assist in software testing and validation.

![Testing Agent](agent-workflow-ss/test-agent-ss.png)

---

## Agent 3: Resilient Agent

The resilient agent explores fault tolerance and workflow recovery.

### Features

* Supports resumable execution using execution IDs
* Continues unfinished workflows after interruption
* Uses idempotent functions to avoid repeating completed tasks

This demonstrates an important property of production-grade AI systems: reliability.

![Resilient Agent](agent-workflow-ss/resilient-test-agent-ss.png)

---

## Key Learnings

Through this project, I learned:

* Building AI agents from scratch
* Tool calling with LLMs
* Agent orchestration using AgentSpan
* Managing local runtimes and API keys
* Designing resilient workflows
* Writing automated tests for agent systems
* Understanding idempotency and workflow recovery

---

## Future Work

* Integrate live weather APIs
* Add conversational memory
* Deploy agents as web applications
* Explore multi-agent systems

---

## Author
**Sriya Panda**
---
Reference : https://youtu.be/YKPO2S6j7MM?si=CnXlNbl4SDsSV5qt
