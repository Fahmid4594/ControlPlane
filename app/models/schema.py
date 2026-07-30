from pydantic import BaseModel
from typing import Optional

class RepositoryEvidence (BaseModel):

    repo_name: str
    is_private: bool

    has_branch_protection: bool
    requires_approving_reviews: bool

    dependabot_alerts_enabled:bool

    automated_security_fixes_enabled: bool

    is_compliant: bool = False