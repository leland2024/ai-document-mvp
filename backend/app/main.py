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
    expansion_mode: Literal["conservative", "policy", "case"] = "conservative"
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
    expansion = {
        "conservative": (
            "拓展说明：本稿采用保守拓展，仅增加衔接、背景性表达和一般性工作要求，"
            "不新增任何事实或具体数据。"
        ),
        "policy": (
            "政策增强（模拟）：应结合近期有效政策把握工作导向，落实规范要求。\n"
            "政策来源：模拟政策资料库（MVP 演示内容，使用前须核验并替换为真实有效政策）。"
        ),
        "case": (
            "参考案例（模拟）：同类活动通常可采用专题研讨、分组协作和阶段复盘等组织形式。\n"
            "说明：以上仅为参考案例与实施建议，不代表本单位已经开展或发生。"
        ),
    }[request.expansion_mode]
    content = (
        f"一、背景与目标\n围绕“{request.topic}”形成统一认识，明确工作目标。\n\n"
        f"二、重点内容\n1. 梳理现状与关键问题。\n2. 制定分阶段行动计划。\n3. 建立成果验收机制。\n\n"
        f"三、内容拓展\n{expansion}\n\n四、撰写要求\n{detail}\n\n"
        "五、后续安排\n明确责任人和时间节点，持续复盘优化。"
    )
    return DraftResponse(title=f"{request.topic}｜{request.document_type}", content=content)
