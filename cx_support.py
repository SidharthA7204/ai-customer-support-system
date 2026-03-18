import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
# Initialize client using environment variable
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_customer_query(query):
    try:
        prompt = f"""
You are a customer support AI assistant.

Analyze the following customer query and return structured output:

Intent: (refund, complaint, inquiry, etc.)
Sentiment: (positive, negative, neutral)
Response: (clear and helpful resolution)

Customer Query: {query}
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"
def run_interactive_mode():
    print("\n🔹 AI Customer Support System")
    print("Type 'exit' to quit\n")

    while True:
        user_query = input("👤 Customer: ")

        if user_query.lower() == "exit":
            print("Exiting system...")
            break

        result = analyze_customer_query(user_query)

        print("\n🤖 AI Analysis:")
        print(result)
        print("-" * 50)


def run_test_cases():
    print("\n🔹 Running Sample Test Cases\n")

    queries = [
        "My order is delayed and I want a refund",
        "The product I received is damaged",
        "Can you tell me the delivery status?",
        "I love your service, great experience!"
    ]

    for q in queries:
        print(f"\n👤 Customer: {q}")
        print("🤖 AI Analysis:")
        print(analyze_customer_query(q))
        print("-" * 50)


if __name__ == "__main__":
    # Run test cases first
    run_test_cases()

    # Then interactive mode
    run_interactive_mode()