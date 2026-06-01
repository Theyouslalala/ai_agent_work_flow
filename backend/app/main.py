import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
from app.config import settings
from app.models.database import engine, Base
from app.api import workflows, agents, llm, prompts, history


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动时创建数据库表
    os.makedirs("data", exist_ok=True)
    Base.metadata.create_all(bind=engine)
    yield
    # 关闭时清理


# 创建 FastAPI 应用
app = FastAPI(
    title="AI Agent Workflow Platform",
    description="AI Agent 工作流平台 API",
    version="1.0.0",
    lifespan=lifespan,
)

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)

# 注册路由
app.include_router(workflows.router, prefix="/api/workflows", tags=["workflows"])
app.include_router(agents.router, prefix="/api/agents", tags=["agents"])
app.include_router(llm.router, prefix="/api/llm", tags=["llm"])
app.include_router(prompts.router, prefix="/api/prompts", tags=["prompts"])
app.include_router(history.router, prefix="/api/history", tags=["history"])

# 静态文件服务（生产环境）
frontend_dist = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend", "dist")
if os.path.exists(frontend_dist):
    app.mount("/", StaticFiles(directory=frontend_dist, html=True))


@app.get("/")
async def root():
    return {"message": "AI Agent Workflow Platform API"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
    )
