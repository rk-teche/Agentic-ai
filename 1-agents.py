from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
# from tavily import TavilyClient
from langchain_tavily import TavilySearch
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file
# tavily = TavilyClient() # it will look for `TAVILY_API_KEY` env variable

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
agent = create_agent(model=llm,tools=tools)

def main():
    print("hello agent")
    # LLM decides which tool to call with which arguments 
    result = agent.invoke({"messages": HumanMessage(content="Search for 3 job posting for Full stack developer in the NCR area in India and list their details") })
    print(result)

if __name__ == "__main__":
    main()