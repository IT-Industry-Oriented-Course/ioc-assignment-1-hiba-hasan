import uuid
import json
from datetime import datetime

class AuditLogger:
    def __init__(self):
        self.file = "audit.log"

    def log_action(
        self,
        action_type: str,
        function_name: str,
        inputs=None,
        outputs=None,
        success=True,
        error=None,
        dry_run=False
    ):
        audit_id = str(uuid.uuid4())
        record = {
            "audit_id": audit_id,
            "timestamp": datetime.utcnow().isoformat(),
            "action_type": action_type,
            "function": function_name,
            "inputs": inputs,
            "outputs": outputs,
            "success": success,
            "error": error,
            "dry_run": dry_run
        }

        with open(self.file, "a") as f:
            f.write(json.dumps(record) + "\n")

        return audit_id
