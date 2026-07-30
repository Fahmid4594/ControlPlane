from fastapi import APIRouter

router = APIRouter()

@router.get("/github-sync")
async def trigger_github_sync():
    return {"status": "Github sync endpoint reacehed (Not implemented yet)"}