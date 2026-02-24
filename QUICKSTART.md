# Quick Start Guide 🚀

Get the Fashion Outfit Generator running in 5 minutes!

## Prerequisites
- Python 3.10+
- Node.js 18+
- Docker & Docker Compose
- Ollama

## One-Command Setup (Recommended)

```bash
# 1. Start MongoDB
docker-compose up -d

# 2. Start in separate terminal - Backend
python -m venv venv
venv\Scripts\activate  # On Linux: source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload

# 3. Start in separate terminal - Ollama
ollama serve
# In another terminal:
ollama pull nomic-embed-text

# 4. Start in separate terminal - Frontend
cd frontend
npm install
npm run dev
```

## Access Points
- **Frontend**: http://localhost:5173
- **API Docs**: http://localhost:8000/docs
- **MongoDB Admin**: http://localhost:8081
- **API**: http://localhost:8000

## First Test

### 1. Add Sample Product (via API Docs or curl)
```bash
curl -X POST "http://localhost:8000/products" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Blue Casual Shirt",
    "brand": "H&M",
    "store": "H&M US",
    "price": 29.99,
    "currency": "USD",
    "color": "blue",
    "description": "Casual blue linen shirt perfect for summer",
    "image_url": "https://...",
    "product_url": "https://...",
    "availability": true,
    "category_internal": "top",
    "google_taxonomy": "Apparel & Accessories > Clothing > Shirts & Tops",
    "style_tags": ["casual", "summer"],
    "vibe_tags": ["casual", "summer"],
    "embedding_vector": [0.1, 0.2, ...]
  }'
```

### 2. Search for Outfit
```bash
curl "http://localhost:8000/outfits/search?vibe=casual-summer"
```

### 3. View Results
Open http://localhost:5173 in browser

## Troubleshooting

**Port Already in Use?**
```bash
# Change ports in vite.config.js and uvicorn command
uvicorn app.main:app --reload --port 8001
```

**Ollama Not Found?**
```bash
# Install from https://ollama.ai
# Then run: ollama pull nomic-embed-text
```

**MongoDB Connection Issues?**
```bash
# Check container status
docker ps
# View logs
docker logs fashion_mongo
```

## Next Steps
1. Run the scrapers to populate products
2. Customize tagging rules in `app/services/tagging_service.py`
3. Adjust outfit scoring weights in `app/services/outfit_service.py`
4. Build UI components in `frontend/src/components/`

## Need Help?
See detailed docs in `README.md`
