from fastapi import FastAPI, status , HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="fastAPI practice")

@app.get("/")
def index():
    return {"message" : "Hello FastApi!..."}

@app.get("/user/{user_id}")
def get_user(user_id : int):
    return {"message" : "fetch" , "type" : str(type(user_id))}

@app.get("/search")
def search(q:str,page:int = 1,limit :int = 20):
    return {"q": q ,"page" : page,"limit" : limit}

class UserCreate(BaseModel):
    name : str
    email : str
    age : int | None = None


@app.post("/create")
def create_user(payload : UserCreate):
    return {"created" : True , "user" : payload.model_dump()}

class ProductCreate(BaseModel):
    name : str = Field(min_length=2,max_length=50)
    price : float = Field(gt=0)
    stock : int = Field(ge=0)


@app.post("/products")
def create_product(p: ProductCreate):
    return{"message" : "product created" , "product" : p.model_dump()}

@app.get("/status" , status_code=status.HTTP_200_OK)
def check_status():
    return {"message" : "200 code sent, all are ok!"  , "created" : True}

FAKEDB = {
    1: "sasi",
    2 : "varman"
}

@app.get("/user/db/{user_id}")
def user_from_db(user_id: int):
    if user_id not in FAKEDB:
        raise HTTPException(status_code=status.HTTP_200_OK, detail="user not exist!")
    else:
        return {"message" : "fetched from db", "user" : FAKEDB[user_id]}


# self practice API ro add an user in fake db.

@app.post("/add/{user_name}")
def add_user(user_name : str):
    if user_name in FAKEDB.values():
        return {"message" : "user already exist..."}
    else:
        FAKEDB[len(FAKEDB)+1] = user_name
        return {"message" : "created"  ,"data" : str(user_name)}


'''Normalisation and Denormalization'''