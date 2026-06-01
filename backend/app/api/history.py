from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.models.history import ExecutionHistory
from app.schemas.history import HistoryResponse, HistoryList

router = APIRouter()


@router.get("/", response_model=HistoryList)
def list_history(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    """获取执行历史"""
    total = db.query(ExecutionHistory).count()
    history = db.query(ExecutionHistory).offset(skip).limit(limit).all()
    return HistoryList(total=total, items=history)


@router.get("/{history_id}", response_model=HistoryResponse)
def get_history(history_id: int, db: Session = Depends(get_db)):
    """获取单次执行详情"""
    history = db.query(ExecutionHistory).filter(ExecutionHistory.id == history_id).first()
    if history is None:
        raise HTTPException(status_code=404, detail="History not found")
    return history


@router.delete("/{history_id}")
def delete_history(history_id: int, db: Session = Depends(get_db)):
    """删除执行记录"""
    history = db.query(ExecutionHistory).filter(ExecutionHistory.id == history_id).first()
    if history is None:
        raise HTTPException(status_code=404, detail="History not found")

    db.delete(history)
    db.commit()
    return {"message": "History deleted successfully"}
