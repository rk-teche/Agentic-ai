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
