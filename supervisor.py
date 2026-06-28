from langchain_ollama import ChatOllama

# Load Ollama Model
llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)


def supervisor_review(response):

    prompt = f"""
You are a Customer Support Supervisor.

Review the following customer response.

If it is correct, rewrite it professionally.

Response:
{response}

Final Answer:
"""

    result = llm.invoke(prompt)

    return result.content


# ----------------------------
# Demo Responses
# ----------------------------

responses = [
    "Refund request has been forwarded for approval.",
    "Reset your password using the Forgot Password option.",
    "Your application crash may be due to an outdated version."
]

for r in responses:

    print("\n============================")
    print("Original Response:")
    print(r)

    print("\nSupervisor Reviewed Response:")

    print(supervisor_review(r))