# Human-in-the-Loop Approval Demo

approval_required = [
    "refund",
    "cancel subscription",
    "subscription cancellation",
    "account closure",
    "close account",
    "compensation",
    "management",
    "escalation"
]


def check_approval(query):
    query = query.lower()

    for keyword in approval_required:
        if keyword in query:
            return True

    return False


queries = [
    "I need a refund.",
    "Please cancel my subscription.",
    "My application crashes.",
    "I forgot my password.",
    "I want compensation.",
    "Close my account."
]

for q in queries:

    print("\n============================")
    print("Customer:", q)

    if check_approval(q):
        print("Status : Human Approval Required")
        print("Supervisor : Request forwarded for manual review.")
    else:
        print("Status : Auto Approved")
        print("Assistant : Response sent to customer.")