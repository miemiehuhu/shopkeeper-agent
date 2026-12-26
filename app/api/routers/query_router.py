import asyncio
from typing import Annotated

from fastapi import APIRouter, Depends
from starlette.responses import StreamingResponse

from app.api.dependencies import get_query_service
from app.api.schemas.query_schema import QuerySchema
from app.services.query_service import QueryService

query_router = APIRouter()


@query_router.post("/api/query")
async def query_handler(
        # FastAPI 会把前端 JSON 请求体自动解析成 QuerySchema
        query: QuerySchema,
        # FastAPI 会调用 get_query_service，递归组装它依赖的仓储和客户端
        query_service: Annotated[QueryService, Depends(get_query_service)],
):
    return StreamingResponse(
        query_service.query(query.query),
        media_type="text/event-stream"
    )
