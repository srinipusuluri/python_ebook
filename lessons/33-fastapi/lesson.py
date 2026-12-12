"""Lesson 33: FastAPI."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="CRM API")

class Account(BaseModel):
    name: str
    revenue: float

accounts = {}

@app.post("/accounts/{account_id}")
def create_account(account_id: str, account: Account):
    if account_id in accounts:
        raise HTTPException(409, "Account already exists")
    accounts[account_id] = account
    return {"id": account_id, **account.model_dump()}

@app.get("/accounts/{account_id}")
def get_account(account_id: str):
    if account_id not in accounts:
        raise HTTPException(404, "Account not found")
    return {"id": account_id, **accounts[account_id].model_dump()}
