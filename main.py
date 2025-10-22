from fastapi import FastAPI
from pydantic import BaseModel

# class ModelName(str, Enum):
#     alexnet = "alexnet"
#     resnet = "resnet"
#     lenet = "lenet"

class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

app = FastAPI()

# @app.get('/models/{model_name}')
# async def get_model(model_name: ModelName):
#     if model_name is ModelName.alexnet:
#         return {'model_name': model_name, 'message': 'Deep Learning FTW!'}
#     return {'model_name': model_name, 'message': 'Have some residuals'}

# fake_items_db = [{'item_name': 'Foo'}, {'item_name': 'Bar'}, {'item_name': 'Baz'}]
#
# @app.get('/items/')
# async def read_item(skip: int = 0, limit: int = 10): # 함수 매개변서는 자동으로 쿼리 매개변수로 해석된다.
#     return fake_items_db[skip: skip + limit]
#
# @app.get('/items/{item_id}')
# async def read_items(item_id: int, q: Union[str, None] = None, short: bool = False):
#     item = {'item_id': item_id}
#     if q:
#         item.update({'q': q})
#     if not short:
#         item.update(
#             {'description': 'This is an amazing item that has a long description'}
#         )
#     return item
#
# @app.get('/users/{user_id/items/{item_id')
# async def read_user_item(
#         user_id: int, item_id: str, q: str | None, short: bool = False
# ):
#     item = {'item_id': item_id, 'owner_id': user_id}
#     if q:
#         item.update({'q': q})
#     if not short:
#         item.update(
#             {'description': 'This is an amazing item that has a long description'}
#         )
#     return item

@app.post('/items/')
async def create_item(item: Item):
    item_dict = item.model_dump() # item.dict()는 Pydantic v2에서 사용 x
    if item.tax is not None:
        price_with_tax = item.price + item.tax
        item_dict.update({'price_with_tax': price_with_tax})
    return item_dict

@app.put('/items/{item_id}')
async def update_item(item_id: int, item: Item, q: str | None = None): # item: Item은 요청 본문의 내용
    result = {'item_id': item_id, **item.model_dump()}
    if q:
        result.update({'q': q})
    if item.tax is not None:
        price_with_tax = item.price + item.tax
        result.update({'price': price_with_tax})
    return result
