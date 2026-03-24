**Agents**

1. A software system that uses LLM as a reasoning engine to decide what actions to take then executed those actions.
2. Agent dynamically determined which steps to take to solve specific task
3. So there no fixed structure, Agent will decide what to do next.

**ReAct Agent architecture**
1. ReAct = Reasoning in acting
2. Agents decided actions and those actions will be manifested through tools.
3. This happen in iterative loops until the task is completed

**Commands**
1. uv add langchain-tavily
    1.1. Tavily helps us to connect agent to the web and give agent a search capabilities
    1.2. Tavily is most popular choice to integrate a `web search` into an agent.
2. uv add tavily-python
    2.1 Original Tavily SDK
3. from langchain.tools import tool
    3.1. Tool is a function that an agent can execute    