from fastapi import FastAPI, Query
from typing import Annotated

app = FastAPI()

# 쿼리 매개변서 리스트 / 다중값
# url: http://localhost:8000/items/?q=foo&q=bar
@app.get('/items/')
async def read_items(q: Annotated[list[str] | None, Query()] = None):
    query_items = {"q": q}
    return query_items

