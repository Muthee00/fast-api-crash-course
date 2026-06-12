import uuid
from fastapi import APIRouter, HTTPException, status
from app.routes.schemas import IssueCreate, IssueUpdate, IssueOut
from app.routes.storage import load_issues, save_data

router = APIRouter(prefix="/api/v1/issues", tags=["issues"])

@router.get("/", response_model=list[IssueOut])
async def get_issues():
    """Retrieve a list of all issues."""
    issues = load_issues()
    return issues


@router.post("/", response_model=IssueOut, status_code=status.HTTP_201_CREATED)
async def create_issue(payload: IssueCreate):
    """Create a new issue."""
    issues = load_issues()
    new_issue = {
        "id": str(uuid.uuid4()),
        "title": payload.title,
        "description": payload.description,
        "status": "open",
        "priority": payload.priority.value
    }
    issues.append(new_issue)
    save_data(issues)
    return new_issue


@router.get("/{issue_id}", response_model=IssueOut)
async def get_issue(issue_id: uuid.UUID):
    """Retrieve a specific issue by its ID."""
    issues = load_issues()
    for issue in issues:
        if issue["id"] == str(issue_id):
            return issue
    raise HTTPException(status_code=404, detail="Issue not found")


@router.put("/{issue_id}", response_model=IssueOut)
async def update_issue(issue_id: uuid.UUID, payload: IssueUpdate):
    """Update an existing issue."""
    issues = load_issues()
    for issue in issues:
        if issue["id"] == str(issue_id):
            if payload.title is not None:
                issue["title"] = payload.title
            if payload.description is not None:
                issue["description"] = payload.description
            if payload.status is not None:
                issue["status"] = payload.status.value
            if payload.priority is not None:
                issue["priority"] = payload.priority.value
            save_data(issues)
            return issue
    raise HTTPException(status_code=404, detail="Issue not found")


@router.delete("/{issue_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_issue(issue_id: uuid.UUID):
    """Delete an issue by its ID."""
    issues = load_issues()
    for i, issue in enumerate(issues):
        if issue["id"] == str(issue_id):
            del issues[i]
            save_data(issues)
            return
    raise HTTPException(status_code=404, detail="Issue not found")