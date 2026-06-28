from graphviz import Digraph

dot = Digraph(
    "CustomerSupport",
    filename="workflow",
    format="png"
)

# Graph appearance
dot.attr(rankdir="TB")
dot.attr("node", shape="box", style="rounded,filled", fillcolor="lightblue", fontname="Arial")
dot.attr("edge", fontname="Arial")

# Start
dot.node("Start", shape="ellipse", fillcolor="lightgreen")

# Main flow
dot.node("Query", "Customer Query")
dot.node("Intent", "Intent Classification")

# Memory path
dot.node("MemoryDB", "SQLite Memory", shape="cylinder", fillcolor="lightyellow")
dot.node("Recall", "Retrieve Previous Issue")

# RAG
dot.node("RAG", "Retrieve Documents\n(ChromaDB + RAG)")

# Agents
dot.node("Sales", "Sales Agent")
dot.node("Tech", "Technical Support Agent")
dot.node("Billing", "Billing Support Agent")
dot.node("Account", "Account Support Agent")

# Approval
dot.node("Approval", "Human Approval Required?", shape="diamond", fillcolor="khaki")

dot.node("Human", "Human Supervisor")
dot.node("Supervisor", "Supervisor Agent")

# Final
dot.node("Response", "Generate Final Response")
dot.node("End", shape="ellipse", fillcolor="lightgreen")

# Connections
dot.edge("Start", "Query")
dot.edge("Query", "Intent")

# Routing
dot.edge("Intent", "RAG", label="Sales")
dot.edge("Intent", "RAG", label="Technical")
dot.edge("Intent", "RAG", label="Billing")
dot.edge("Intent", "RAG", label="Account")

dot.edge("Intent", "MemoryDB", label="Memory Query")
dot.edge("MemoryDB", "Recall")
dot.edge("Recall", "End")

# RAG -> Agents
dot.edge("RAG", "Sales")
dot.edge("RAG", "Tech")
dot.edge("RAG", "Billing")
dot.edge("RAG", "Account")

# Store memory
dot.edge("Sales", "MemoryDB")
dot.edge("Tech", "MemoryDB")
dot.edge("Billing", "MemoryDB")
dot.edge("Account", "MemoryDB")

# Approval
dot.edge("MemoryDB", "Approval")

dot.edge("Approval", "Human", label="Yes")
dot.edge("Approval", "Supervisor", label="No")

dot.edge("Human", "Response")
dot.edge("Supervisor", "Response")

dot.edge("Response", "End")

# Generate image
dot.render(cleanup=True)

print("Workflow diagram created successfully!")