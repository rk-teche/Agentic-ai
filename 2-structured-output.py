from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
# from tavily import TavilyClient
from langchain_tavily import TavilySearch
from dotenv import load_dotenv

from typing import List
from pydantic import BaseModel, Field # pydantic is used to define a structure data scheme like data parsing, de<->searialization, type validations

load_dotenv()  # Load environment variables from .env file
# tavily = TavilyClient() # it will look for `TAVILY_API_KEY` env variable

class Source(BaseModel):
    """Schema for a source used by the agent"""
    url: str = Field(description="The URL of the source")

class AgentResponse(BaseModel):
    """Schema for agent response with answer and sources"""
    answer:str = Field(description="The agent's answer to the query")
    sources: List[Source] = Field(default_factory=list, description="List of sources use to generate the answers")


# @tool # Now this function becomes langChain tool
# def search(query: str) -> str: # now langChain will take all the meta data of the tool like tool name, arguments and description and plug all these are tool meta data in LLM calls
#     """
#     Tool that searches over internet
#     Args:
#         query: the query to search for
#     Returns:
#         the search result
#     """
#     print(f"Searching for {query}")
#     return tavily.search(query=query)

# Latest AI models can have multiple tool calls with different query then provide the results.
llm = ChatOpenAI(model="gpt-3.5-turbo")
# tools = [search]
tools = [TavilySearch()]

# here we didn't mention when to call this tool that will decide by LLM itself
agent = create_agent(model=llm,tools=tools, response_format=AgentResponse)

def main():
    print("hello agent")
    # LLM decides which tool to call with which arguments 
    result = agent.invoke({"messages": HumanMessage(content="Search for 3 job posting for Full stack developer in the NCR area in India from LinkedIn and list their details") })
    print(result)

if __name__ == "__main__":
    main()