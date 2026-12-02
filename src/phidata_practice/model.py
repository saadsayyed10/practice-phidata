from dotenv import load_dotenv
load_dotenv()

from phi.agent import Agent, RunResponse
from phi.model.google import Gemini

agent = Agent(
    model=Gemini(id="gemini-3.5-flash-lite"),
    markdown=True
)

question:str = input("Ask a question: ")

print("\n\n")

# Print response directly
response: RunResponse = agent.run(question)
# print(response.content)

# Shows thinking as well
agent.print_response(question)