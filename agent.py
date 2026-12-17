from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    max_retries=2,
    api_key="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"
)

memory = InMemorySaver()
helpful_assistant = create_agent(
    model=llm,
    tools=[],
    system_prompt="You are a helpful assistant.",
    checkpointer=memory
    
)
