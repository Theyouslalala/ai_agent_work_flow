from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.schemas.workflow import (
    WorkflowCreate,
    WorkflowUpdate,
    WorkflowResponse,
    WorkflowList,
)
from app.services.workflow_service import WorkflowService

router = APIRouter()


@router.get("/", response_model=WorkflowList)
def list_workflows(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """获取所有工作流"""
    service = WorkflowService(db)
    total = len(service.list_workflows(skip=0, limit=10000))
    workflows = service.list_workflows(skip=skip, limit=limit)
    return WorkflowList(total=total, items=workflows)


@router.post("/", response_model=WorkflowResponse)
def create_workflow(workflow: WorkflowCreate, db: Session = Depends(get_db)):
    """创建工作流"""
    service = WorkflowService(db)
    return service.create_workflow(workflow)


@router.get("/{workflow_id}", response_model=WorkflowResponse)
def get_workflow(workflow_id: int, db: Session = Depends(get_db)):
    """获取单个工作流"""
    service = WorkflowService(db)
    workflow = service.get_workflow(workflow_id)
    if workflow is None:
        raise HTTPException(status_code=404, detail="Workflow not found")
    return workflow


@router.put("/{workflow_id}", response_model=WorkflowResponse)
def update_workflow(
    workflow_id: int,
    workflow: WorkflowUpdate,
    db: Session = Depends(get_db),
):
    """更新工作流"""
    service = WorkflowService(db)
    result = service.update_workflow(workflow_id, workflow)
    if result is None:
        raise HTTPException(status_code=404, detail="Workflow not found")
    return result


@router.delete("/{workflow_id}")
def delete_workflow(workflow_id: int, db: Session = Depends(get_db)):
    """删除工作流"""
    service = WorkflowService(db)
    if not service.delete_workflow(workflow_id):
        raise HTTPException(status_code=404, detail="Workflow not found")
    return {"message": "Workflow deleted successfully"}


@router.post("/{workflow_id}/execute")
async def execute_workflow(workflow_id: int, db: Session = Depends(get_db)):
    """执行工作流"""
    service = WorkflowService(db)
    try:
        result = await service.execute_workflow(workflow_id, {})
        return {
            "success": result.success,
            "final_output": result.final_output,
            "error": result.error,
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
