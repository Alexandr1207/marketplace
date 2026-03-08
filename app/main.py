from fastapi import FastAPI, Depends

from app.auth import oauth2_scheme
from app.routers.auth import router as auth_router
from app.routers.categories import router as category_router
from app.routers.products import router as products_router

app = FastAPI()

app.include_router(auth_router)
app.include_router(category_router)
app.include_router(products_router)


@app.get("/users/me")
async def read_users_me(token: str = Depends(oauth2_scheme)):
    return {"token": token}