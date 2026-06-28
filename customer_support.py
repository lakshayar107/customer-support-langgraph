from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# -----------------------------
# STATE
# -----------------------------
class CustomerState(TypedDict):
    query: str
    department: str
    response: str


# -----------------------------
# NODES
# -----------------------------
def classify_intent(state: CustomerState):
    query = state["query"].lower()

    if any(word in query for word in ["price", "pricing", "plan", "subscription"]):
        dept = "Sales"

    elif any(word in query for word in ["password", "account", "profile", "activate", "deactivate"]):
        dept = "Account"

    elif any(word in query for word in ["error", "crash", "install", "login", "configuration"]):
        dept = "Technical"

    elif any(word in query for word in ["refund", "payment", "invoice", "billing"]):
        dept = "Billing"

    else:
        dept = "General"

    print(f"Intent Classified: {dept}")

    return {
        "department": dept
    }


def sales_agent(state: CustomerState):
    return {"response": "Handled by Sales Department"}


def technical_agent(state: CustomerState):
    return {"response": "Handled by Technical Support"}


def billing_agent(state: CustomerState):
    return {"response": "Handled by Billing Department"}


def account_agent(state: CustomerState):
    return {"response": "Handled by Account Department"}


# -----------------------------
# ROUTER
# -----------------------------
def router(state: CustomerState):
    return state["department"]


# -----------------------------
# GRAPH
# -----------------------------
builder = StateGraph(CustomerState)

builder.add_node("IntentClassifier", classify_intent)
builder.add_node("Sales", sales_agent)
builder.add_node("Technical", technical_agent)
builder.add_node("Billing", billing_agent)
builder.add_node("Account", account_agent)

builder.add_edge(START, "IntentClassifier")

builder.add_conditional_edges(
    "IntentClassifier",
    router,
    {
        "Sales": "Sales",
        "Technical": "Technical",
        "Billing": "Billing",
        "Account": "Account",
    },
)

builder.add_edge("Sales", END)
builder.add_edge("Technical", END)
builder.add_edge("Billing", END)
builder.add_edge("Account", END)

graph = builder.compile()


# -----------------------------
# TEST
# -----------------------------
queries = [
    "What are your pricing plans?",
    "My password is not working.",
    "My application crashes.",
    "I need a refund."
]

for q in queries:
    print("\n==========================")
    print("Query:", q)

    result = graph.invoke(
        {
            "query": q,
            "department": "",
            "response": ""
        }
    )

    print(result["response"])