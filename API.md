# API Documentation

## Base URL
```
http://localhost:8000
```

## Authentication
Currently no authentication required. In production, add JWT or OAuth2.

---

## Products Endpoints

### List All Products
```
GET /products
```

**Query Parameters:**
- `limit` (optional): Number of products to return (default: 100)
- `category` (optional): Filter by category (top|bottom|accessory|shoe)
- `store` (optional): Filter by store (H&M US|Amazon US|Nordstrom US)

**Response:**
```json
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "title": "Blue Linen Shirt",
    "brand": "H&M",
    "store": "H&M US",
    "price": 29.99,
    "currency": "USD",
    "color": "blue",
    "description": "Casual linen shirt",
    "image_url": "https://...",
    "product_url": "https://...",
    "availability": true,
    "category_internal": "top",
    "google_taxonomy": "Apparel & Accessories > Clothing > Shirts & Tops",
    "style_tags": ["casual", "summer"],
    "vibe_tags": ["casual"],
    "embedding_vector": [0.1, 0.2, ...],
    "created_at": "2026-02-24T10:00:00",
    "updated_at": "2026-02-24T10:00:00",
    "last_checked_at": "2026-02-24T10:00:00"
  }
]
```

**Example:**
```bash
curl "http://localhost:8000/products?limit=10&category=top"
```

---

## Outfits Endpoints

### Search Outfits by Vibe
```
GET /outfits/search?vibe={vibe_query}
```

**Query Parameters:**
- `vibe` (required): User's fashion vibe/mood (e.g., "minimal", "date-night", "90s")

**Response:**
```json
{
  "outfit": {
    "top": {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "title": "Blue Linen Shirt",
      "brand": "H&M",
      "price": 29.99,
      "image_url": "https://...",
      "color": "blue",
      "availability": true
    },
    "bottom": {
      "id": "660e8400-e29b-41d4-a716-446655440001",
      "title": "White Linen Shorts",
      "brand": "H&M",
      "price": 39.99,
      "image_url": "https://...",
      "color": "white",
      "availability": true
    },
    "accessory": {
      "id": "770e8400-e29b-41d4-a716-446655440002",
      "title": "Straw Hat",
      "brand": "Amazon",
      "price": 19.99,
      "image_url": "https://...",
      "color": "beige",
      "availability": true
    },
    "shoe": {
      "id": "880e8400-e29b-41d4-a716-446655440003",
      "title": "White Sneakers",
      "brand": "Nordstrom",
      "price": 89.99,
      "image_url": "https://...",
      "color": "white",
      "availability": true
    }
  },
  "score": 0.87
}
```

**Example:**
```bash
curl "http://localhost:8000/outfits/search?vibe=casual-summer"
```

### Get Specific Outfit
```
GET /outfits/{outfit_id}
```

**Response:**
```json
{
  "id": "950e8400-e29b-41d4-a716-446655440004",
  "top": "550e8400-e29b-41d4-a716-446655440000",
  "bottom": "660e8400-e29b-41d4-a716-446655440001",
  "accessory": "770e8400-e29b-41d4-a716-446655440002",
  "shoe": "880e8400-e29b-41d4-a716-446655440003",
  "vibe": "casual-summer",
  "score": 0.87,
  "created_at": "2026-02-24T10:00:00",
  "updated_at": "2026-02-24T10:00:00"
}
```

---

## Admin Endpoints

### Trigger Product Refresh
```
POST /admin/refresh
```

**Description:** Manually trigger the refresh worker to update prices and availability for all products.

**Response:**
```json
{
  "status": "refresh started"
}
```

**Example:**
```bash
curl -X POST "http://localhost:8000/admin/refresh"
```

---

## Error Handling

### Error Response Format
```json
{
  "detail": "Error description"
}
```

### Common Status Codes
- `200 OK` - Successful request
- `400 Bad Request` - Invalid query parameters
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

**Example Error:**
```bash
curl "http://localhost:8000/outfits/invalid-id"
# Response:
# {
#   "detail": "Outfit not found"
# }
```

---

## Rate Limiting & Caching

Currently no rate limiting or caching implemented. Consider adding:
- Redis cache for frequently searched vibes
- Rate limiting (e.g., 100 requests/minute per IP)
- ETag support for caching

---

## Pagination (Future)

Coming soon:
```
GET /products?page=1&per_page=20
GET /products?offset=0&limit=20
```

---

## Filtering (Future)

Advanced filters planned:
```
GET /products?price_min=10&price_max=100&brand=H&M&color=blue
```

---

## WebSocket Events (Future)

Real-time updates:
```
WS /ws/products/stream
WS /ws/outfits/recommendations
```

---

## Webhook Support (Future)

Events for:
- New product added
- Product price changed
- Product out of stock
- Outfit generated
