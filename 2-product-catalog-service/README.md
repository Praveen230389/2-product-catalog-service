# 2-product-catalog-service

FastAPI microservice serving the storefront product catalog on port `8001`.

## Endpoints
- `GET /health` — Liveness probe
- `GET /ready` — Readiness probe (reports `DB_PASSWORD` ESO secret injection status)
- `GET /api/products` — Full product catalog JSON
- `GET /api/products/{product_id}` — Single SKU lookup

## Security
- Multi-stage `python:3.11-slim` image running as non-root UID `10001`
- NetworkPolicy restricts ingress on TCP `8001` strictly to `frontend` pods
