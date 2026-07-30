from app.models.schema import RepositoryEvidence

def normalize_github_data(raw_json: dict) -> RepositoryEvidence:


    repo_data = raw_json.get("repository") or {}

    repo_name = repo_data.get("name", "unknown_repository")
    is_private = repo_data.get("private",False)

    branch_data = raw_json.get("branch_protection") or {}
    has_branch_protection = branch_data.get("enabled",False)
    requires_approving_reviews = branch_data.get("required_reviews", False)


    security_data = repo_data.get("security_and_analysis") or {}

    dependabot_status = security_data.get("dependabot_security_updates", {}).get("status")
    dependabot_enabled = (dependabot_status == "enabled")

    advanced_security_status = security_data.get("advanced_security", {}).get("status")
    automated_fixes_enabled = (advanced_security_status == "enabled")

    return RepositoryEvidence(
        repo_name=repo_name,
        is_private=is_private,
        has_branch_protection=has_branch_protection,
        requires_approving_reviews=requires_approving_reviews,
        dependabot_alerts_enabled=dependabot_enabled,
        automated_security_fixes_enabled=automated_fixes_enabled






    )
