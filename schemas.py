from pydantic import BaseModel
from typing import Any, List, Optional

class AgentResponse(BaseModel):
    success: bool
    action_taken: str
    data: Optional[Any]
    warnings: List[str]
    errors: List[str]
    audit_id: str
