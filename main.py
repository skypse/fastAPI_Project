from fastapi import FastAPI

app = FastAPI()

# importando as rotas de autenticação
from auth_routes import auth_router
# importanto as rotas de ordens
from order_routes import order_router

app.include_router(auth_router)
app.include_router(order_router)

