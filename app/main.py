import os
from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="Product Catalog Service",
    version="1.0.0",
    description="Catalog microservice on port 8001 with AWS Secrets Manager status awareness.",
)

CATALOG = [
    {
        "id": "sku-01",
        "name": "Machined Aluminum Desk Tray",
        "category": "Workspace",
        "price": 68.00,
        "stock": 42,
        "description": "Bead-blasted 6061 aluminum valet tray with silicone base pad.",
    },
    {
        "id": "sku-02",
        "name": "Reference Studio Headphones",
        "category": "Audio",
        "price": 249.00,
        "stock": 18,
        "description": "Open-back planar drivers tuned for flat mixing and long sessions.",
    },
    {
        "id": "sku-03",
        "name": "Ballistic Ripstop Daypack 22L",
        "category": "Carry",
        "price": 165.00,
        "stock": 25,
        "description": "Waterproof YKK AquaGuard zippers with suspended 16-inch laptop sleeve.",
    },
    {
        "id": "sku-04",
        "name": "Tactile Mechanical Keypad",
        "category": "Workspace",
        "price": 115.00,
        "stock": 31,
        "description": "Hot-swappable QMK/VIA 65% board with PBT dye-sub keycaps.",
    },
    {
        "id": "sku-05",
        "name": "USB-C DAC & Headphone Amp",
        "category": "Audio",
        "price": 139.00,
        "stock": 14,
        "description": "32-bit/384kHz balanced desktop converter in milled steel housing.",
    },
    {
        "id": "sku-06",
        "name": "Modular Cable Organizer",
        "category": "Carry",
        "price": 42.00,
        "stock": 60,
        "description": "Structured Cordura pouch for GaN chargers, SSDs, and braided leads.",
    },
]


def secret_injected() -> bool:
    return bool(os.getenv("DB_PASSWORD", "").strip())


@app.get("/health")
def health():
    return {"status": "healthy", "service": "2-product-catalog-service", "port": 8001}


@app.get("/ready")
def ready():
    return {
        "status": "ready",
        "service": "2-product-catalog-service",
        "db_password_injected": secret_injected(),
    }


@app.get("/api/products")
def list_products():
    return {
        "service": "2-product-catalog-service",
        "count": len(CATALOG),
        "db_password_injected": secret_injected(),
        "products": CATALOG,
    }


@app.get("/api/products/{product_id}")
def get_product(product_id: str):
    for item in CATALOG:
        if item["id"] == product_id:
            return item
    raise HTTPException(status_code=404, detail="Product not found")
