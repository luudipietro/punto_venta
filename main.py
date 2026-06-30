from fastapi import FastAPI

from routes import product

app = FastAPI(title="Tienda de Ropa API")

# Incluir los routers
app.include_router(product.router)

@app.get("/")
def read_root():
    return {"message": "API de Tienda de Ropa en funcionamiento"}