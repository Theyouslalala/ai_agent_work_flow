from typing import Optional, List, Any
from sqlalchemy.orm import Session
from app.models.workflow import Workflow
from app.schemas.workflow import WorkflowCreate, WorkflowUpdate
from app.core.workflow_engine import workflow_engine
from loguru import logger


class WorkflowService:
    def __init__(self, db: Session):
        self.db = db

    def list_workflows(self, skip: int = 0, limit: int = 100) -> List[Workflow]:
        return self.db.query(Workflow).offset(skip).limit(limit).all()

    def get_workflow(self, workflow_id: int) -> Optional[Workflow]:
        return self.db.query(Workflow).filter(Workflow.id == workflow_id).first()

    def create_workflow(self, workflow: WorkflowCreate) -> Workflow:
        definition_dict = None
        if workflow.definition is not None:
            definition_dict = workflow.definition.model_dump()

        db_workflow = Workflow(
            name=workflow.name,
            description=workflow.description,
            definition=definition_dict,
        )
        try:
            self.db.add(db_workflow)
            self.db.commit()
            self.db.refresh(db_workflow)
        except Exception:
            self.db.rollback()
            raise
        return db_workflow

    def update_workflow(self, workflow_id: int, workflow: WorkflowUpdate) -> Optional[Workflow]:
        db_workflow = self.get_workflow(workflow_id)
        if db_workflow is None:
            return None

        update_data = workflow.model_dump(exclude_unset=True)

        if "definition" in update_data and update_data["definition"] is not None:
            if hasattr(update_data["definition"], "model_dump"):
                update_data["definition"] = update_data["definition"].model_dump()

        for key, value in update_data.items():
            setattr(db_workflow, key, value)

        try:
            self.db.commit()
            self.db.refresh(db_workflow)
        except Exception:
            self.db.rollback()
            raise
        return db_workflow

    def delete_workflow(self, workflow_id: int) -> bool:
        db_workflow = self.get_workflow(workflow_id)
        if db_workflow is None:
            return False
        try:
            self.db.delete(db_workflow)
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise
        return True

    async def execute_workflow(self, workflow_id: int, input_data: Any) -> Any:
        db_workflow = self.get_workflow(workflow_id)
        if db_workflow is None:
            raise ValueError(f"Workflow {workflow_id} not found")

        if db_workflow.definition is None:
            raise ValueError(f"Workflow {workflow_id} has no definition")

        workflow_engine.load_workflow(workflow_id, db_workflow.definition)
        result = await workflow_engine.execute_workflow(workflow_id, input_data)
        return result
