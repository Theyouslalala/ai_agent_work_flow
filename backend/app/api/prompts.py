from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.models.prompt import PromptTemplate
from app.schemas.prompt import PromptCreate, PromptUpdate, PromptResponse, PromptList

router = APIRouter()


@router.get("/", response_model=PromptList)
def list_prompts(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    """获取所有 Prompt 模板"""
    total = db.query(PromptTemplate).count()
    prompts = db.query(PromptTemplate).offset(skip).limit(limit).all()
    return PromptList(total=total, items=prompts)


@router.post("/", response_model=PromptResponse)
def create_prompt(prompt: PromptCreate, db: Session = Depends(get_db)):
    """创建 Prompt 模板"""
    db_prompt = PromptTemplate(
        name=prompt.name,
        description=prompt.description,
        template=prompt.template,
        variables=prompt.variables,
        category=prompt.category,
    )
    db.add(db_prompt)
    db.commit()
    db.refresh(db_prompt)
    return db_prompt


@router.get("/{prompt_id}", response_model=PromptResponse)
def get_prompt(prompt_id: int, db: Session = Depends(get_db)):
    """获取单个 Prompt 模板"""
    prompt = db.query(PromptTemplate).filter(PromptTemplate.id == prompt_id).first()
    if prompt is None:
        raise HTTPException(status_code=404, detail="Prompt template not found")
    return prompt


@router.put("/{prompt_id}", response_model=PromptResponse)
def update_prompt(prompt_id: int, prompt: PromptUpdate, db: Session = Depends(get_db)):
    """更新 Prompt 模板"""
    db_prompt = db.query(PromptTemplate).filter(PromptTemplate.id == prompt_id).first()
    if db_prompt is None:
        raise HTTPException(status_code=404, detail="Prompt template not found")

    update_data = prompt.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_prompt, key, value)

    db.commit()
    db.refresh(db_prompt)
    return db_prompt


@router.delete("/{prompt_id}")
def delete_prompt(prompt_id: int, db: Session = Depends(get_db)):
    """删除 Prompt 模板"""
    prompt = db.query(PromptTemplate).filter(PromptTemplate.id == prompt_id).first()
    if prompt is None:
        raise HTTPException(status_code=404, detail="Prompt template not found")

    db.delete(prompt)
    db.commit()
    return {"message": "Prompt template deleted successfully"}
