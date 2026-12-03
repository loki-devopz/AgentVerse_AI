from pydantic import BaseModel, Field
from typing import Any

class AgentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    description: str = ""
    role: str = "General assistant"
    system_prompt: str = ""
    model_provider: str = "demo"
    model_name: str = "demo-agent"
    configuration: dict[str, Any] = {}

class AgentOut(AgentCreate):
    id: int
    class Config:
        from_attributes = True

class RunRequest(BaseModel):
    goal: str = Field(min_length=3, max_length=5000)

class ToolRequest(BaseModel):
    tool_name: str
    input: dict[str, Any] = {}

class MemoryCreate(BaseModel):
    content: str = Field(min_length=1, max_length=10000)
    metadata: dict[str, Any] = {}

class MemorySearch(BaseModel):
    query: str = Field(min_length=1, max_length=1000)
