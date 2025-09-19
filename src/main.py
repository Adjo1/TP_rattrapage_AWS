from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="API de gestion des ventes de produits de Luxe")

# Modèle de produit
class Product(BaseModel):
    id: int
    name: str
    price: float
    description: str | None = None

# "Base de données" en mémoire
products: List[Product] = []

# 📜 Lister les produits
@app.get("/products", response_model=List[Product])
def get_products():
    return products

# ➕ Ajouter un produit
@app.post("/products", response_model=Product)
def add_product(product: Product):
    # Vérifie si l’ID existe déjà
    for p in products:
        if p.id == product.id:
            raise HTTPException(status_code=400, detail="ID déjà utilisé")
    products.append(product)
    return product

# 🔍 Récupérer un produit par son ID
@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id: int):
    for product in products:
        if product.id == product_id:
            return product
    raise HTTPException(status_code=404, detail="Produit non trouvé")

