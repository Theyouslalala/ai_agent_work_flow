from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.schemas.agent import AgentCreate, AgentUpdate, AgentResponse, AgentList
from app.services.agent_service import AgentService

router = APIRouter()


@router.get("/", response_model=AgentList)
def list_agents(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    """获取所有 Agent"""
    service = AgentService(db)
    total = len(service.list_agents(skip=0, limit=10000))
    agents = service.list_agents(skip=skip, limit=limit)
    return AgentList(total=total, items=agents)


@router.post("/", response_model=AgentResponse)
def create_agent(agent: AgentCreate, db: Session = Depends(get_db)):
    """创建 Agent"""
    service = AgentService(db)
    return service.create_agent(agent)


@router.get("/{agent_id}", response_model=AgentResponse)
def get_agent(agent_id: int, db: Session = Depends(get_db)):
    """获取单个 Agent"""
    service = AgentService(db)
    agent = service.get_agent(agent_id)
    if agent is None:
        raise HTTPException(status_code=404, detail="Agent not found")
    return agent


@router.put("/{agent_id}", response_model=AgentResponse)
def update_agent(agent_id: int, agent: AgentUpdate, db: Session = Depends(get_db)):
    """更新 Agent"""
    service = AgentService(db)
    result = service.update_agent(agent_id, agent)
    if result is None:
        raise HTTPException(status_code=404, detail="Agent not found")
    return result


@router.delete("/{agent_id}")
def delete_agent(agent_id: int, db: Session = Depends(get_db)):
    """删除 Agent"""
    service = AgentService(db)
    if not service.delete_agent(agent_id):
        raise HTTPException(status_code=404, detail="Agent not found")
    return {"message": "Agent deleted successfully"}


@router.post("/{agent_id}/execute")
async def execute_agent(agent_id: int, db: Session = Depends(get_db)):
    """执行 Agent"""
    service = AgentService(db)
    try:
        result = await service.execute_agent(agent_id, "")
        return {
            "success": result.success,
            "output": result.output,
            "error": result.error,
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
