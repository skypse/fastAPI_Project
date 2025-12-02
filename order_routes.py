from fastapi import APIRouter

order_router = APIRouter(prefix="/pedidos", tags=["Pedidos"])

@order_router.get("/listar")
async def pedidos():
    """
    Rota para listar todos os pedidos.
    """
    return {"message": "Você acessou a lista de pedidos"}