Command use -

1. pip install uv
2. uv init
3. uv add langchain -> to add .venv virtual environment and package is now install in this virutal enviroment.
   3.1. Now when run the project, it picks up python version from virtual env and run the code
4. uv add langchain-openai || uv add langchain-anthropic
    4.1. These are service provide, feel free to add more if needed
5. uv add python-dotenv
    5.1 Help to read .env variable
6. uv add black isort
    6.1 Used in project formatting
7. Search for python .gitignore file and add it
8. uv add langchain-ollama
    8.1. Free model to test the AI model
9. PromptTemplates - a wrapper class around a prompt to make it dynamically
10. ChatOpenAI - A chat model and a wrapper over the open API
    10.1. This is going to be our primary interface for interacting with LLMs and it is the standard way that `langchain` help us to talk those `LLMs`
11. langchain Chain - It's workflow that connects multiple components in linked chain together in a sequence where output of one step becomes the input of the next steps
    11.1. Each steps can be -
            1. LLM calls
            2. A prompt
            3. Data transformation
            4. Tool call
12. 
