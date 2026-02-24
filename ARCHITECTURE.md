# Architecture & Development Guide

## System Architecture 🏛️

```
┌─────────────────────────────────────────────────────────────────┐
│                         Frontend (React + Vite)                 │
│                    http://localhost:5173                        │
└────────────────────────────┬────────────────────────────────────┘
                             │ HTTP/HTTPS
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    API Gateway (FastAPI)                        │
│                  http://localhost:8000                          │
│  ┌──────────────┬──────────────────┬──────────────────────────┐ │
│  │  /products   │  /outfits        │  /admin                  │ │
│  └──────────────┴──────────────────┴──────────────────────────┘ │
└─┬──────────┬──────────────┬───────────────────────────────────────┘
  │          │              │
  ▼          ▼              ▼
┌────────┐ ┌──────────────┐ ┌────────────────────────────────────┐
│Services│ │  Database    │ │    External Services               │
└────────┘ │  (MongoDB)   │ └────────────────────────────────────┘
           │  localhost   │
           │   :27017     │
           └──────────────┘
```

### Service Layers

#### 1. **Presentation Layer** (Frontend)
- React components for UI
- TailwindCSS styling
- Zustand for state management
- React Query for data fetching

#### 2. **API Layer** (FastAPI)
- REST endpoints for products and outfits
- Request validation using Pydantic
- CORS and error handling
- Request/response logging

#### 3. **Service Layer** (Business Logic)
- `embedding_service.py` - Vector generation via Ollama
- `tagging_service.py` - Extract style/vibe tags
- `taxonomy_mapper.py` - Map to Google taxonomy
- `outfit_service.py` - Generate and score outfits

#### 4. **Repository Layer** (Data Access)
- `ProductRepository` - CRUD operations for products
- `OutfitRepository` - CRUD operations for outfits
- MongoDB async driver (Motor)

#### 5. **External Services**
- **Ollama** - Local embedding generation
- **MongoDB** - Document storage
- **Scrapy** - Web scraping

---

## Module Responsibilities 📦

### `embedding_service.py`
**Purpose**: Generate semantic vector embeddings for text

**Key Methods:**
- `embed(text: str) -> List[float]` - Convert text to embedding vector
- `cosine_similarity(vec1, vec2) -> float` - Calculate similarity score

**Flow:**
```
User Query → HTTP POST to Ollama → Vector Response
```

### `taxonomy_mapper.py`
**Purpose**: Map product text to Google taxonomy categories

**Key Methods:**
- `map_taxonomy(title, description) -> str` - Extract taxonomy path
- `map_internal_category(taxonomy) -> str` - Map to internal category

**Example:**
```
"Blue T-Shirt" → "Apparel & Accessories > Clothing > Shirts & Tops"
```

### `tagging_service.py`
**Purpose**: Extract style and vibe tags from product description

**Key Methods:**
- `extract_tags(title, description) -> Tuple[List[str], List[str]]`

**Example:**
```
"Minimal Blue Linen Shirt" → (["minimal"], ["casual", "minimal"])
```

### `outfit_service.py`
**Purpose**: Generate complete 4-piece outfits based on user vibe

**Key Methods:**
- `generate_outfit(user_vibe: str) -> Dict` - Main outfit generation
- `score_outfit(outfit, vibe) -> float` - Score outfit quality

**Algorithm:**
1. Embed user vibe query
2. Retrieve top similar products (via embedding similarity)
3. Group by category
4. Select best from each category
5. Score outfit using weighted factors

### Repositories (`repositories.py`)
**Purpose**: Abstract data access patterns

**Methods:**
```python
ProductRepository:
  - insert_product()
  - get_product()
  - list_products()
  - update_product()
  - create_indexes()

OutfitRepository:
  - insert_outfit()
  - get_outfit()
  - list_outfits()
```

---

## Data Flow Diagrams 📊

### Outfit Generation Flow
```
User Input (Browser)
       │
       ▼ HTTP GET /outfits/search?vibe=minimal
   FastAPI Endpoint
       │
       ▼ Transform vibe to vector
 Embedding Service (Ollama)
       │
       ▼ Get vibe vector
  Product Repository
       │
       ▼ Query top 500 similar products
    MongoDB
       │
       ▼ Group by category, score outfit
 Outfit Service
       │
       ▼ Return top outfit + score
    FastAPI
       │
       ▼ JSON Response
 React Component (Display)
```

### Product Refresh Flow
```
Scheduled Task (APScheduler)
       │
       ▼ Trigger refresh_worker.py
 Background Job
       │
       ▼ For each product:
       │  1. Fetch product page
       │  2. Extract price/availability
       │  3. Update DB
       ▼
    MongoDB
```

---

## Adding New Features 🎯

### Example: Add Color Filter to Search

**Step 1: Update Schema**
```python
# app/models/schemas.py
# Already has 'color' field, no change needed
```

**Step 2: Update Repository**
```python
# app/db/repositories.py
async def list_products_by_color(self, color: str):
    return await self.collection.find({"color": color.lower()}).to_list()
```

**Step 3: Update Outfit Service**
```python
# app/services/outfit_service.py
async def generate_outfit(self, user_vibe: str, color_filter: str = None):
    # Add color constraint to product filtering
```

**Step 4: Update API Route**
```python
# app/api/outfits.py
@router.get("/search")
async def search_outfits(vibe: str, color: str = None):
    # Pass color_filter to outfit service
```

**Step 5: Test**
```bash
curl "http://localhost:8000/outfits/search?vibe=minimal&color=blue"
```

---

## Environment Configuration 🔧

### Development vs Production

**Development** (`.env.dev`):
```env
DEBUG=true
MONGODB_URI=mongodb://localhost:27017
OLLAMA_EMBED_URL=http://localhost:11434/api/embeddings
```

**Production** (`.env.prod`):
```env
DEBUG=false
MONGODB_URI=mongodb+srv://user:pass@cluster.mongodb.net/
OLLAMA_EMBED_URL=https://api.ollama.io/embeddings
```

---

## Testing Strategy 🧪

### Unit Tests
```python
# tests/services/test_embedding_service.py
def test_embed_returns_vector():
    service = EmbeddingService()
    result = await service.embed("test text")
    assert len(result) == 384
    assert all(isinstance(x, float) for x in result)
```

### Integration Tests
```python
# tests/api/test_outfits.py
def test_search_outfits_returns_valid_outfit():
    response = client.get("/outfits/search?vibe=minimal")
    assert response.status_code == 200
    assert "outfit" in response.json()
    assert all(k in response.json()["outfit"] for k in ["top", "bottom", "shoe", "accessory"])
```

### Load Testing
```bash
# Using Apache Bench
ab -n 1000 -c 100 "http://localhost:8000/outfits/search?vibe=casual"
```

---

## Performance Optimization 📈

### 1. Caching
```python
# Cache outfit searches
from functools import lru_cache

@lru_cache(maxsize=1000)
async def search_outfits(vibe):
    # Returns cached results for repeated searches
```

### 2. Database Indexing
```python
# Already implemented in create_indexes()
# Indexes on: category_internal, store, price, vibe_tags, embedding_vector
```

### 3. Lazy Loading
```javascript
// React: Load products on-demand
const [products, setProducts] = useState([]);
const [loading, setLoading] = useState(false);

useEffect(() => {
  fetchProducts();
}, []);
```

### 4. Vector Search Optimization
```python
# Use approximate nearest neighbor search (e.g., FAISS)
from faiss import IndexFlatL2
index = IndexFlatL2(embedding_dim)
```

---

## Deployment & Scaling 🚀

### Docker Deployment
```dockerfile
FROM python:3.11
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Kubernetes Deployment
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: fashion-outfit-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: fashion-outfit-api
  template:
    metadata:
      labels:
        app: fashion-outfit-api
    spec:
      containers:
      - name: api
        image: fashion-outfit-api:latest
        ports:
        - containerPort: 8000
```

### Scaling Strategies
1. **Horizontal Scaling**: Add more API replicas behind load balancer
2. **Database Sharding**: Partition products by store
3. **Caching Layer**: Add Redis for frequently accessed data
4. **CDN**: Serve images from CloudFront/CloudFlare

---

## Monitoring & Logging 📊

### Structured Logging
```python
import logging

logger = logging.getLogger(__name__)
logger.info("Generated outfit for vibe: %s with score: %f", vibe, score)
```

### Metrics
- API response time
- Outfit generation success rate
- MongoDB query latency
- Ollama embedding time

### Alerts
- Product refresh job failures
- High API error rates
- Database connection errors
- Memory usage > 80%

---

## Security Considerations 🔒

### 1. Input Validation
```python
# Already using Pydantic for validation
class Product(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    price: float = Field(..., ge=0)
```

### 2. Rate Limiting
```python
from slowapi import Limiter
limiter = Limiter(key_func=get_remote_address)

@router.get("/outfits/search")
@limiter.limit("100/minute")
async def search_outfits(vibe: str):
    pass
```

### 3. CORS
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
```

### 4. Authentication
```python
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer

security = HTTPBearer()

async def get_current_user(credentials = Depends(security)):
    # Verify JWT token
    pass
```

---

## Troubleshooting Common Issues 🐛

### Issue: "Cannot connect to Ollama"
**Solution:**
```bash
# Ensure Ollama is running
ollama serve
# In another terminal, test:
curl http://localhost:11434/api/tags
```

### Issue: "MongoDB connection timeout"
**Solution:**
```bash
# Check MongoDB container
docker ps | grep mongo
docker logs fashion_mongo
# Restart if needed
docker restart fashion_mongo
```

### Issue: "Embed function returns same vector for different inputs"
**Solution:**
```python
# Ensure different text produces different embeddings
# Check Ollama model is properly loaded
ollama show nomic-embed-text
```

---

## Learning Resources 📚

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [MongoDB Async Driver (Motor)](https://motor.readthedocs.io/)
- [Ollama API Docs](https://github.com/ollama/ollama/blob/main/README.md)
- [Scrapy Tutorial](https://docs.scrapy.org/)
- [React + Vite Guide](https://vitejs.dev/guide/)
- [Vector Search](https://platform.openai.com/docs/guides/embeddings)
