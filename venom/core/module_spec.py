from pydantic import BaseModel, Field
from typing import Dict, List, Literal


class ModuleSpec(BaseModel):
    name: str
    kind: Literal["action", "sensor", "transform", "output"]
    requires_capabilities: List[str] = Field(default_factory=list)
    produces: List[str] = Field(default_factory=list)
    risk: Literal["low", "medium", "high"] = "low"
    platforms: List[str] = Field(default_factory=lambda: ["linux"])
    entrypoint: str
    description: str = ""