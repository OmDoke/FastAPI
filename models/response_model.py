from pydantic import BaseModel, Field
from typing import List
from enum import Enum

class Sentiment(str, Enum):
    POSITIVE = "positive"
    NEUTRAL = "neutral"
    NEGATIVE = "negative"

class Difficulty(str, Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"

class GenerateResponse(BaseModel):
    summary: str = Field(..., description="2-3 sentence explanation of the provided text")
    keywords: List[str] = Field(..., description="5-7 relevant keywords", min_items=5, max_items=7)
    sentiment: Sentiment = Field(..., description="The overall sentiment of the text")
    use_cases: List[str] = Field(..., description="3 practical use cases", min_items=3, max_items=3)
    difficulty: Difficulty = Field(..., description="Estimated difficulty level of the text")
