"""Mock CRM tools. Replace with an authorized Salesforce integration."""

def get_account(account_id: str) -> dict:
    demo = {"001-demo": {"name": "ABC Corporation", "industry": "Technology"}}
    return demo.get(account_id, {"error": "Account not found"})
