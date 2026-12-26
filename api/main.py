
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional

from agents.manager_agent import manager_agent
from agents.sales_agent import sales_agent
from agents.support_agent import support_agent
from agents.inventory_agent import inventory_agent
from agents.marketing_agent import marketing_agent

from core.agent_adapter import run_agent


app = FastAPI(
    title="Retail Multi-Agent API - Method 2",
    description="Independent agent APIs for n8n orchestration",
    version="2.0.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "https://shrill-mode-e799.beiranvand2013.workers.dev",
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


# Request models

class CustomerRequest(BaseModel):
    message: str = Field(..., min_length=1)
    order_id: Optional[int] = None
    customer_phone: Optional[str] = None
    category: Optional[str] = None


class SalesRequest(BaseModel):
    message: str = Field(..., min_length=1)


class SupportRequest(BaseModel):
    order_id: int
    customer_phone: str


class CategoryRequest(BaseModel):
    category: Optional[str] = None


# Response model

class AgentAPIResponse(BaseModel):
    agent_name: str
    success: bool
    message: str
    error: Optional[str] = None


def format_response(result):
    return AgentAPIResponse(
        agent_name=result.agent_name,
        success=result.success,
        message=result.message,
        error=result.error,
    )


# System endpoints

@app.get("/")
def root():
    return {
        "message": "Retail Multi-Agent API is running.",
        "status": "online",
        "method": "n8n",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
    }


# Independent Sales Agent API

@app.post(
    "/agents/sales",
    response_model=AgentAPIResponse,
)
def sales_endpoint(request: SalesRequest):

    result = run_agent(
        "sales",
        sales_agent,
        request.message,
    )

    return format_response(result)


# Independent Support Agent API

@app.post(
    "/agents/support",
    response_model=AgentAPIResponse,
)
def support_endpoint(request: SupportRequest):

    result = run_agent(
        "support",
        support_agent,
        request.order_id,
        request.customer_phone,
    )

    return format_response(result)


# Independent Inventory Agent API

@app.post(
    "/agents/inventory",
    response_model=AgentAPIResponse,
)
def inventory_endpoint(request: CategoryRequest):

    result = run_agent(
        "inventory",
        inventory_agent,
        request.category,
    )

    return format_response(result)


# Independent Marketing Agent API

@app.post(
    "/agents/marketing",
    response_model=AgentAPIResponse,
)
def marketing_endpoint(request: CategoryRequest):

    result = run_agent(
        "marketing",
        marketing_agent,
        request.category,
    )

    return format_response(result)


# Original Manager Agent API

@app.post(
    "/chat",
    response_model=AgentAPIResponse,
)
def chat(request: CustomerRequest):

    result = manager_agent(
        user_message=request.message,
        order_id=request.order_id,
        customer_phone=request.customer_phone,
        category=request.category,
    )

    return format_response(result)
