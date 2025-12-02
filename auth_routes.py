from fastapi import APIRouter

auth_router = APIRouter(prefix="/auth", tags=["Auth"])

@auth_router.get("/login")
async def login():
    """
    Rota para fazer login.
    """
    return {"message": "Você está logado"}