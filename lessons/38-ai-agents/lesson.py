"""Lesson 38: AI Agents."""

# Simplified bounded tool-calling loop using the OpenAI Responses API
import json
from openai import OpenAI

client = OpenAI()

def get_customer(customer_id: int):
    return {
        "customer_id": customer_id,
        "name": "ABC Corporation",
        "revenue": 500000
    }

tool_schema = [{
    "type": "function",
    "name": "get_customer",
    "description": "Retrieve a customer by ID.",
    "parameters": {
        "type": "object",
        "properties": {"customer_id": {"type": "integer"}},
        "required": ["customer_id"],
        "additionalProperties": False
    },
    "strict": True
}]

response = client.responses.create(
    model="gpt-4.1-mini",
    input="Find customer 1001.",
    tools=tool_schema
)

for item in response.output:
    if item.type == "function_call":
        args = json.loads(item.arguments)
        result = get_customer(**args)
        print(result)  # A full agent loop would return this to the model.
