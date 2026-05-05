from pydantic import BaseModel
from typing import List


class ClassificationOutput(BaseModel):
    intent: str
    agent: str
    entities: List[str]
    safety: str = "safe"


class PortfolioItem(BaseModel):
    symbol: str
    value: float


class UserContext(BaseModel):
    portfolio: List[PortfolioItem] = []