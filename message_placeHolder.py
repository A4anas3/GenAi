from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

# Build prompt template properly
chat_template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful customer support agent."),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{query}")
])

# Load chat history (convert to HumanMessage list)
chat_history = []
with open("chat_history.txt") as f:
    for line in f.readlines():
        line = line.strip()
        if line:
            chat_history.append(HumanMessage(content=line))

# Check  history
print(chat_history)

# Invoke prompt with structured messages
prompt = chat_template.invoke({
    "chat_history": chat_history,
    "query": "Where is refund?"
})

print(prompt)
