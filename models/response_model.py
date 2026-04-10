from pydantic import BaseModel, Field
from typing import List
from enum import Enum

class GenerateResponse(BaseModel):
    answer: str = Field(..., description="A direct, helpful and detailed answer to the user's query.")
    companies_mentioned: List[str] = Field(default=[], description="List of specific company names mentioned or relevant to the query.")
    key_topics: List[str] = Field(default=[], description="The core skills or topics identified in the query.")
    next_steps: List[str] = Field(default=[], description="2-3 practical next steps or actionable advice for the user.")
