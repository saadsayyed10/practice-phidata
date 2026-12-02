from dotenv import load_dotenv
load_dotenv()

from phi.agent import Agent, RunResponse
from phi.tools.googlesearch import GoogleSearch
from phi.model.google import Gemini

agent = Agent(
    model=Gemini(id="gemini-3.5-flash-lite"),
    tools=[GoogleSearch()],
    description="You are a news agent that helps users find the latest news.",
    instructions=[
        "Given a topic by the user, respond with 4 latest news items about that topic.",
        "Search for 10 news items and select the top 4 unique items.",
        "Search in English and in French.",
    ],
    show_tool_calls=True,
)

question:str = input("Ask a question: ")

print("\n\n")

# Print response directly
response: RunResponse = agent.run(question)
print(response.content)

# Shows thinking as well
# agent.print_response(question)