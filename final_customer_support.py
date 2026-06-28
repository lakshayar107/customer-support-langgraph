# ==========================================
# AI Powered Customer Support System
# Final Integrated Project
# ==========================================

from typing import TypedDict
import sqlite3

from langgraph.graph import StateGraph, END

from langchain_ollama import ChatOllama

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# ------------------------------------------
# Load Ollama Model
# ------------------------------------------

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)

# ------------------------------------------
# Load ChromaDB
# ------------------------------------------

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)

retriever = vectorstore.as_retriever(search_kwargs={"k":2})

# ------------------------------------------
# SQLite Memory
# ------------------------------------------

conn = sqlite3.connect("memory.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS customer_memory(
id INTEGER PRIMARY KEY AUTOINCREMENT,
customer_name TEXT,
issue TEXT
)
""")

conn.commit()


def save_memory(name, issue):

    cursor.execute(
        "INSERT INTO customer_memory(customer_name,issue) VALUES (?,?)",
        (name, issue)
    )

    conn.commit()


def get_previous_issue(name):

    cursor.execute(
        "SELECT issue FROM customer_memory WHERE customer_name=? ORDER BY id DESC LIMIT 1",
        (name,)
    )

    row = cursor.fetchone()

    if row:
        return row[0]

    return "No previous issue found."


# ------------------------------------------
# LangGraph State
# ------------------------------------------

class SupportState(TypedDict):

    query: str

    customer_name: str

    intent: str

    retrieved_context: str

    approval_required: bool

    response: str

# ------------------------------------------
# Intent Classification Node
# ------------------------------------------

def classify_intent(state: SupportState):

    query = state["query"].lower()

    if "previous support issue" in query:
        state["intent"] = "Memory"

    elif any(word in query for word in
             ["refund", "invoice", "payment", "billing"]):

        state["intent"] = "Billing"

    elif any(word in query for word in
             ["price", "pricing", "plan", "subscription"]):

        state["intent"] = "Sales"

    elif any(word in query for word in
             ["password", "account", "profile"]):

        state["intent"] = "Account"

    else:

        state["intent"] = "Technical"

    print("\nIntent :", state["intent"])

    return state
# ------------------------------------------
# RAG Retrieval Node
# ------------------------------------------

def retrieve_documents(state: SupportState):

    docs = retriever.invoke(state["query"])

    context = "\n\n".join([doc.page_content for doc in docs])

    state["retrieved_context"] = context

    print("\nRetrieved Documents Successfully")

    return state


# ------------------------------------------
# Sales Support Agent
# ------------------------------------------

def sales_agent(state: SupportState):

    prompt = f"""
You are a Sales Support Executive.

Answer the customer's question using the context below.

Context:
{state["retrieved_context"]}

Customer Query:
{state["query"]}

Answer:
"""

    state["response"] = llm.invoke(prompt).content

    return state


# ------------------------------------------
# Technical Support Agent
# ------------------------------------------

def technical_agent(state: SupportState):

    prompt = f"""
You are a Technical Support Engineer.

Use the following documentation.

Context:
{state["retrieved_context"]}

Customer Query:
{state["query"]}

Answer:
"""

    state["response"] = llm.invoke(prompt).content

    return state


# ------------------------------------------
# Billing Support Agent
# ------------------------------------------

def billing_agent(state: SupportState):

    prompt = f"""
You are a Billing Support Executive.

Use the following company information.

Context:
{state["retrieved_context"]}

Customer Query:
{state["query"]}

Answer:
"""

    state["response"] = llm.invoke(prompt).content

    return state


# ------------------------------------------
# Account Support Agent
# ------------------------------------------

def account_agent(state: SupportState):

    prompt = f"""
You are an Account Support Executive.

Use the following context.

Context:
{state["retrieved_context"]}

Customer Query:
{state["query"]}

Answer:
"""

    state["response"] = llm.invoke(prompt).content

    return state


# ------------------------------------------
# Memory Node
# ------------------------------------------

def memory_node(state: SupportState):

    if state["intent"] == "Memory":

        previous = get_previous_issue(state["customer_name"])

        state["response"] = f"Your previous support issue was: {previous}"

    else:

        save_memory(
            state["customer_name"],
            state["query"]
        )

    return state


# ------------------------------------------
# Human Approval Node
# ------------------------------------------

def human_approval(state: SupportState):

    query = state["query"].lower()

    keywords = [

        "refund",

        "cancel subscription",

        "subscription cancellation",

        "close account",

        "account closure",

        "compensation",

        "management",

        "escalation"

    ]

    state["approval_required"] = False

    for word in keywords:

        if word in query:

            state["approval_required"] = True

            break

    if state["approval_required"]:

        state["response"] = (
            "Your request has been forwarded "
            "to our Human Supervisor for approval."
        )

    return state
# ------------------------------------------
# Supervisor Node
# ------------------------------------------

def supervisor(state: SupportState):

    if state["approval_required"]:
        return state

    prompt = f"""
You are a Customer Support Supervisor.

Review the following response.
If required, improve it professionally.

Response:
{state["response"]}

Final Answer:
"""

    state["response"] = llm.invoke(prompt).content

    return state


# ------------------------------------------
# Routing Function
# ------------------------------------------

def route_department(state: SupportState):

    return state["intent"]


# ------------------------------------------
# Build LangGraph
# ------------------------------------------

workflow = StateGraph(SupportState)

workflow.add_node("Intent", classify_intent)

workflow.add_node("Retrieve", retrieve_documents)

workflow.add_node("Sales", sales_agent)

workflow.add_node("Technical", technical_agent)

workflow.add_node("Billing", billing_agent)

workflow.add_node("Account", account_agent)

workflow.add_node("Memory", memory_node)

workflow.add_node("Approval", human_approval)

workflow.add_node("Supervisor", supervisor)


workflow.set_entry_point("Intent")


workflow.add_conditional_edges(

    "Intent",

    route_department,

    {

        "Sales": "Retrieve",

        "Technical": "Retrieve",

        "Billing": "Retrieve",

        "Account": "Retrieve",

        "Memory": "Memory"

    }

)


workflow.add_conditional_edges(

    "Retrieve",

    route_department,

    {

        "Sales": "Sales",

        "Technical": "Technical",

        "Billing": "Billing",

        "Account": "Account"

    }

)


workflow.add_edge("Sales", "Memory")
workflow.add_edge("Technical", "Memory")
workflow.add_edge("Billing", "Memory")
workflow.add_edge("Account", "Memory")

workflow.add_conditional_edges(
    "Memory",
    lambda state: "END" if state["intent"] == "Memory" else "Approval",
    {
        "END": END,
        "Approval": "Approval",
    },
)

workflow.add_edge("Approval", "Supervisor")

workflow.add_edge("Supervisor", END)


graph = workflow.compile()

# ------------------------------------------
# Demonstration Queries
# ------------------------------------------

queries = [

    {
        "customer_name": "David",
        "query": "What are the pricing plans available for your software?"
    },

    {
        "customer_name": "David",
        "query": "I forgot my account password."
    },

    {
        "customer_name": "David",
        "query": "My application crashes whenever I upload a file."
    },

    {
        "customer_name": "David",
        "query": "I need a refund for my annual subscription."
    },

    {
        "customer_name": "David",
        "query": "What was my previous support issue?"
    }

]


for q in queries:

    print("\n" + "=" * 60)

    print("Customer:")

    print(q["query"])

    print()

    result = graph.invoke(

        {

            "query": q["query"],

            "customer_name": q["customer_name"],

            "intent": "",

            "retrieved_context": "",

            "approval_required": False,

            "response": ""

        }

    )

    print("\nFinal Response:\n")

    print(result["response"])


conn.close()