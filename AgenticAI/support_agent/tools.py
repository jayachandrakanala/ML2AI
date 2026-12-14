import json
import logging
from typing import Any, Dict, List, Optional
from langchain_core.tools import tool
from pydantic import BaseModel, Field, ValidationError

logger = logging.getLogger("support_agent.tools")

class OrderlookupInput(BaseModel):
    order_id: str = Field(..., min_length=3, max_length=64,pattern=r"^[A-Za-z0-9_-]+$")
    customer_id: str | None = Field(default=None,min_length=3, max_length=64)

class PaymentlookupInput(BaseModel):
    payment_id: str | None = Field(default=None,min_length=3, max_length=64)
    order_id: str | None = Field(default=None,min_length=3, max_length=64)


ORDER_DB: dict[str,dict[str, Any]] = {
    "ORD-0001": {
        "order_id": "ORD-0001",
        "customer_id": "CUS-0048",
        "payment_id": "PAY-0897",
        "status": "shipped",
        "carrier":"USPS",
        "tracking_num":"U678899999777",
        "fragile_goods": "no",
        "items":[
            {"type":"mobile", "sku":"sku-samsung-0025","qty":1}, 
            {"type":"book", "sku":"sku-book-0010","qty":2}]
    },
    "ORD-0002": {
        "order_id": "ORD-0002",
        "customer_id": "CUS-0018",
        "payment_id": "PAY-0675",
        "status": "delivered",
        "carrier":"FEDEX",
        "tracking_num":"F678899009700",
        "fragile_goods": "yes",
        "items":[
            {"type":"mug", "sku":"sku-mug-0025","qty":2}, 
            {"type":"tv", "sku":"sku-tv-0010","qty":1}]
    },
    "ORD-0003": {
        "order_id": "ORD-0003",
        "customer_id": "CUS-0011",
        "payment_id": "PAY-0452",
        "status": "delayed",
        "carrier":"FEDEX",
        "tracking_num":"F678877005701",
        "fragile_goods": "no",
        "items":[
            {"type":"table", "sku":"sku-table-0075","qty":1}, 
            {"type":"chair", "sku":"sku-chair-0510","qty":4}]
    }
}

PAYMENT_DB: dict[str,dict[str, Any]] = {
    "PAY-0897": {
        "payment_id": "PAY-0897",
        "order_id": "ORD-0001",
        "amount":"USPS",
        "currency":"U678899999777",
        "method": "debit_card_0637",
        "status": "pending",
    },
    "PAY-0675": {
        "payment_id": "PAY-675",
        "order_id": "ORD-0002",
        "amount":258.45,
        "currency":"USD",
        "method": "credit_card_0987",
        "status": "processed",
    },
    "PAY-0452": {
        "payment_id": "PAY-452",
        "order_id": "ORD-0003",
        "amount":453.50,
        "currency":"USD",
        "method": "apple_pay",
        "status": "captured",
    }
}

@tool("get_order_status", args_schema=OrderlookupInput)
def get_order_status(order_id: str, customer_id: str | None = None) -> str:
    """Lookup the order current shipping and delivery status and linked payment id"""
    order = ORDER_DB.get(order_id.upper())

    if not order:
        return json.dumps({"Found": False, "error": "ORDER_NOT_FOUND", "order_id":order_id})
    if customer_id and order["customer_id"] != customer_id:
        return json.dumps({"Found": False, "error": "CUSTOMER_MISMATCH", "customer_id": customer_id})
    return json.dumps({"Found": True, "order":order})


@tool("get_payment_status", args_schema=PaymentlookupInput)
def get_payment_status(payment_id: str | None = None, order_id: str | None = None) -> str:
    """Lookup the payment status by payment_id or associated customer order_id"""
    if payment_id:
        payment = PAYMENT_DB.get(payment_id.upper())
        if not payment:
            return json.dumps({"Found": False, "error": "PAYMENT_NOT_FOUND", "payment_id":payment_id})
        return json.dumps({"Found": True, "payment":payment})

    if order_id:
        order = ORDER_DB.get(order_id.upper())
        if not order:
            return json.dumps({"Found": False, "error": "ORDER_NOT_FOUND", "order_id":order_id})
        payment = PAYMENT_DB.get(order["payment_id"])
        return json.dumps({"found": True, "payment": payment})
    return json.dumps(
        {
            "found": False,
            "error": "MISSING_IDENTIFIER",
            "message": "Provide payment_id or order_id.",
        }
    )

TOOLS = [get_order_status, get_payment_status]

TOOLS_BY_NAME = {t.name: t for t in TOOLS}

def invoke_tools_safely(name: str, raw_args: dict[str, Any]) -> str:
    """Execute tool by name and return structured JSON so that graph execution never crash"""
    tool_obj = TOOLS_BY_NAME.get(name)
    if not tool_obj:
        return json.dumps({"ok": False, "error": "UNKNOWN_TOOL_CALL", "tool": name})

    args = raw_args or {}
    try:
        output = tool_obj.invoke(args)
        return json.dumps({"ok": True, "data": output})
    except ValidationError as exec:
        return json.dumps({
            "ok": False,
            "error": "INVALID_TOOL_ARGS",
            "tool": name,
            "details": json.loads(exec.json())
        })
    except Exception as exec:
        logger.exception(f"Tool {name} execution failed with expected error")
        return json.dumps({
            "ok": False,
            "error": "UNEXPECTED_TOOL_ERROR",
            "tool": name,
            "details": str(exec)
        })


response = invoke_tools_safely("get_order_status", {"order_id":"ORD-0002"})
print(json.loads(response))

response = invoke_tools_safely("get_payment_status", {"order_id":"ORD-0002"})
print(json.loads(response))