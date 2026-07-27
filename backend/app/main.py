from datetime import UTC, datetime
from typing import Literal

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .config import get_settings

settings = get_settings()
app = FastAPI(title=settings.app_name, version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class DraftRequest(BaseModel):
    topic: str = Field(min_length=2, max_length=120)
    document_type: Literal["工作总结", "项目方案", "会议纪要", "通知公告"] = "项目方案"
    requirements: str = Field(default="", max_length=500)


class DraftResponse(BaseModel):
    title: str
    content: str
    source: Literal["mock"] = "mock"


@app.get("/api/health")
def health() -> dict[str, str | bool]:
    return {
        "status": "ok",
        "service": settings.app_name,
        "dify_mock_mode": settings.dify_mock_mode,
        "timestamp": datetime.now(UTC).isoformat(),
    }


@app.post("/api/drafts", response_model=DraftResponse)
def create_draft(request: DraftRequest) -> DraftResponse:
    """Return deterministic mock content; no Dify network request is made in this MVP."""
    detail = request.requirements or "内容清晰、结构完整，突出可执行性"
    content = (
        f"一、背景与目标\n围绕“{request.topic}”形成统一认识，明确工作目标。\n\n"
        f"二、重点内容\n1. 梳理现状与关键问题。\n2. 制定分阶段行动计划。\n3. 建立成果验收机制。\n\n"
        f"三、撰写要求\n{detail}\n\n四、后续安排\n明确责任人和时间节点，持续复盘优化。"
    )
    return DraftResponse(title=f"{request.topic}｜{request.document_type}", content=content)
