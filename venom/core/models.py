from pydantic import BaseModel, Field
from typing import Any, Dict, List, Literal, Optional


class HostProfile(BaseModel):
    os_name: str
    distro: str
    kernel: str
    cpu_cores: int
    ram_mb: int
    disk_total_mb: int
    disk_free_mb: int
    current_user: str
    available_tools: List[str] = Field(default_factory=list)
    capabilities: List[str] = Field(default_factory=list)


class IntentSpec(BaseModel):
    goal: str
    target: Dict[str, Any] = Field(default_factory=dict)
    constraints: Dict[str, Any] = Field(default_factory=dict)
    required_outputs: List[str] = Field(default_factory=list)
    risk_level: Literal["low", "medium", "high"] = "low"


class PlanStep(BaseModel):
    action: str
    args: Dict[str, Any] = Field(default_factory=dict)
    requires_confirmation: bool = False


class ActionPlan(BaseModel):
    steps: List[PlanStep] = Field(default_factory=list)


class ActionResult(BaseModel):
    success: bool
    output: Any = None
    error: Optional[str] = None