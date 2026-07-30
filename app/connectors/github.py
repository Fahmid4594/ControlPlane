import httpx
from typing import Any
from app.core.config import settings

class GitHubConnector:
    def __init__(self, owner: str, repo: str):
        self.owner = owner
        self.repo = repo
        self.base_url = "https://api.github.com"
        
        self.headers = {
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {settings.GITHUB_TOKEN}",
            "X-GitHub-Api-Version": "2022-11-28"
        }

    async def collect(self) -> dict[str, Any]:
        raw_evidence = {}
        
        async with httpx.AsyncClient(headers=self.headers, base_url=self.base_url, timeout=10.0) as client:
            
            # 1. Fetch base repository settings
            repo_url = f"/repos/{self.owner}/{self.repo}"
            repo_response = await client.get(repo_url)
            
            if repo_response.status_code == 200:
                repo_data = repo_response.json()
                raw_evidence["repository"] = repo_data
                
                default_branch = repo_data.get("default_branch", "main")
                
                # 2. Fetch branch protection rules
                branch_url = f"/repos/{self.owner}/{self.repo}/branches/{default_branch}/protection"
                branch_response = await client.get(branch_url)
                if branch_response.status_code == 200:
                    raw_evidence["branch_protection"] = branch_response.json()
                else:
                    raw_evidence["branch_protection_error"] = {"status_code": branch_response.status_code}
                
                # 3. Check vulnerability alerts
                vuln_url = f"/repos/{self.owner}/{self.repo}/vulnerability-alerts"
                vuln_response = await client.get(vuln_url)
                raw_evidence["vulnerability_alerts"] = {"status_code": vuln_response.status_code}

                # 4. Check automated security fixes
                fixes_url = f"/repos/{self.owner}/{self.repo}/automated-security-fixes"
                fixes_response = await client.get(fixes_url)
                if fixes_response.status_code == 200:
                    raw_evidence["automated_security_fixes"] = fixes_response.json()
                else:
                    raw_evidence["automated_security_fixes_error"] = {"status_code": fixes_response.status_code}
                    
            else:
                raw_evidence["repository_error"] = {"status_code": repo_response.status_code}

        # The return statement must be at the very end, outside the HTTP client block
        return raw_evidence