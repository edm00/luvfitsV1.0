# Deployment Guide 🚀

Complete production deployment guide for Fashion Outfit Generator.

---

## Pre-Deployment Checklist ✓

- [ ] Security: All `.env` secrets updated
- [ ] Database: Backup strategy in place
- [ ] Frontend: Build optimized
- [ ] Backend: Error handling complete
- [ ] Logging: Monitoring setup
- [ ] Testing: All tests passing
- [ ] Documentation: Updated

---

## Option 1: Docker Deployment (Recommended)

### Step 1: Create Dockerfile

**Backend Dockerfile** (`Dockerfile.backend`):
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY app/ ./app/
COPY .env .

# Expose port
EXPOSE 8000

# Run with Gunicorn
CMD ["gunicorn", "-w", "4", "-k", "uvicorn.workers.UvicornWorker", \
     "-b", "0.0.0.0:8000", "app.main:app"]
```

**Frontend Dockerfile** (`Dockerfile.frontend`):
```dockerfile
FROM node:18-alpine AS builder

WORKDIR /app
COPY frontend/package*.json ./
RUN npm install
COPY frontend/ ./
RUN npm run build

FROM nginx:alpine
COPY --from=builder /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

### Step 2: Docker Compose for Production

**docker-compose.prod.yml**:
```yaml
version: '3.8'

services:
  mongodb:
    image: mongo:7.0
    environment:
      MONGO_INITDB_ROOT_USERNAME: ${MONGO_USER}
      MONGO_INITDB_ROOT_PASSWORD: ${MONGO_PASSWORD}
    volumes:
      - mongo_data:/data/db
    ports:
      - "27017:27017"
    restart: always

  api:
    build:
      context: .
      dockerfile: Dockerfile.backend
    environment:
      MONGODB_URI: mongodb://${MONGO_USER}:${MONGO_PASSWORD}@mongodb:27017
      DB_NAME: fashion_outfit_db
      OLLAMA_EMBED_URL: http://ollama:11434/api/embeddings
    depends_on:
      - mongodb
    ports:
      - "8000:8000"
    restart: always

  frontend:
    build:
      context: .
      dockerfile: Dockerfile.frontend
    ports:
      - "80:80"
    depends_on:
      - api
    restart: always

  ollama:
    image: ollama/ollama:latest
    ports:
      - "11434:11434"
    volumes:
      - ollama_data:/root/.ollama
    restart: always

volumes:
  mongo_data:
  ollama_data:
```

### Step 3: Build & Deploy

```bash
# Build images
docker-compose -f docker-compose.prod.yml build

# Start containers
docker-compose -f docker-compose.prod.yml up -d

# View logs
docker-compose -f docker-compose.prod.yml logs -f api

# Stop services
docker-compose -f docker-compose.prod.yml down
```

---

## Option 2: AWS Deployment

### Step 1: Setup RDS MongoDB

```bash
# Create MongoDB Atlas cluster
# 1. Go to mongoDB Atlas
# 2. Create cluster
# 3. Get connection string: mongodb+srv://user:pass@cluster.mongodb.net/

# Update .env
MONGODB_URI=mongodb+srv://<user>:<password>@<cluster>.mongodb.net/fashion_outfit_db
```

### Step 2: Deploy Backend on EC2

```bash
# SSH into EC2 instance
ssh -i key.pem ec2-user@<instance-ip>

# Install dependencies
chmod +x ~/deploy.sh
~/deploy.sh

# Install Python & dependencies
sudo yum install python3 python3-pip
pip3 install -r requirements.txt

# Start service with systemd
sudo tee /etc/systemd/system/fashion-api.service > /dev/null <<EOF
[Unit]
Description=Fashion Outfit API
After=network.target

[Service]
Type=notify
User=ec2-user
WorkingDirectory=/app
ExecStart=/usr/local/bin/gunicorn -w 4 -k uvicorn.workers.UvicornWorker app.main:app
Restart=always
Environment="PATH=/home/ec2-user/.local/bin"

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl start fashion-api
sudo systemctl enable fashion-api
```

### Step 3: Deploy Frontend on S3 + CloudFront

```bash
# Build frontend
cd frontend
npm run build

# Upload to S3
aws s3 sync dist/ s3://fashion-outfit-generator/

# Create CloudFront distribution
# 1. Go to AWS CloudFront
# 2. Create distribution
# 3. Set S3 as origin
# 4. Configure CORS
```

### Step 4: Setup Load Balancer & Auto-Scaling

```bash
# Create Application Load Balancer
aws elb create-load-balancer \
  --load-balancer-name fashion-api-lb \
  --listeners Protocol=HTTP,LoadBalancerPort=80,InstancePort=8000

# Create Auto-Scaling Group
aws autoscaling create-auto-scaling-group \
  --auto-scaling-group-name fashion-api-asg \
  --launch-configuration-name fashion-api-lc \
  --min-size 2 \
  --max-size 5 \
  --desired-capacity 3
```

---

## Option 3: Kubernetes Deployment

### Step 1: Create K8s Manifests

**deployment.yaml**:
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: fashion-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: fashion-api
  template:
    metadata:
      labels:
        app: fashion-api
    spec:
      containers:
      - name: api
        image: fashion-outfit-api:latest
        ports:
        - containerPort: 8000
        env:
        - name: MONGODB_URI
          valueFrom:
            secretKeyRef:
              name: db-secret
              key: mongodb-uri
        resources:
          requests:
            cpu: 100m
            memory: 256Mi
          limits:
            cpu: 500m
            memory: 512Mi
---
apiVersion: v1
kind: Service
metadata:
  name: fashion-api-service
spec:
  type: LoadBalancer
  selector:
    app: fashion-api
  ports:
  - protocol: TCP
    port: 80
    targetPort: 8000
```

### Step 2: Deploy to K8s

```bash
# Create secret
kubectl create secret generic db-secret --from-literal=mongodb-uri=$MONGODB_URI

# Deploy
kubectl apply -f deployment.yaml

# Check status
kubectl get pods
kubectl get svc

# View logs
kubectl logs -f deployment/fashion-api

# Scale
kubectl scale deployment fashion-api --replicas=5
```

---

## Option 4: Vercel + Firebase Deployment

### Frontend (Vercel)

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
cd frontend
vercel --prod
```

### Backend (Firebase Cloud Functions)

Convert FastAPI to Cloud Functions:
```python
# Convert to Flask for Firebase
from flask import Flask, jsonify
from app.services.outfit_service import OutfitService

app = Flask(__name__)

@app.route('/outfits/search', methods=['GET'])
def search_outfits():
    vibe = request.args.get('vibe')
    # ... outfit generation logic
    return jsonify(outfit)

if __name__ == '__main__':
    app.run()
```

Deploy:
```bash
firebase init functions
firebase deploy --only functions
```

---

## Setup HTTPS & SSL

### Let's Encrypt with Certbot

```bash
# Install Certbot
sudo apt-get install certbot python3-certbot-nginx

# Generate certificate
sudo certbot certonly --standalone -d yourdomain.com

# Auto-renew
sudo systemctl enable certbot.timer
sudo systemctl start certbot.timer
```

### Configure Nginx

**nginx.conf**:
```nginx
server {
    listen 80;
    server_name yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl;
    server_name yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

---

## Database Backup Strategy

### Automated Backups

```bash
# Daily MongoDB export
0 2 * * * /usr/bin/mongodump --out=/backups/$(date +\%Y-\%m-\%d)

# Upload to S3
0 3 * * * aws s3 sync /backups/ s3://fashion-backups/

# Keep only 30 days
find /backups -mtime +30 -delete
```

### Point-in-Time Recovery

```bash
# Restore from backup
mongorestore --drop /backups/2026-02-24/
```

---

## Monitoring & Logging

### Prometheus Metrics

```python
from prometheus_client import Counter, Histogram

outfit_searches = Counter('outfit_searches_total', 'Total outfit searches')
search_duration = Histogram('outfit_search_duration_seconds', 'Outfit search duration')

@router.get("/outfits/search")
async def search_outfits(vibe: str):
    outfit_searches.inc()
    with search_duration.time():
        # ... generate outfit
    return outfit
```

### Structured Logging

```python
import logging
import json

logger = logging.getLogger(__name__)

def log_event(event_type: str, data: dict):
    logger.info(json.dumps({
        "event": event_type,
        "timestamp": datetime.utcnow().isoformat(),
        "data": data
    }))
```

### ELK Stack Setup

```yaml
# docker-compose.yml additions
elasticsearch:
  image: docker.elastic.co/elasticsearch/elasticsearch:8.0.0
  environment:
    discovery.type: single-node

kibana:
  image: docker.elastic.co/kibana/kibana:8.0.0
  ports:
    - "5601:5601"

filebeat:
  image: docker.elastic.co/beats/filebeat:8.0.0
  volumes:
    - /var/log/fashion:/app/logs
```

---

## Performance Optimization

### Database Optimization

```javascript
// Create indexes for common queries
db.products.createIndex({ "vibe_tags": 1 })
db.products.createIndex({ "category_internal": 1 })
db.products.createIndex({ "store": 1 })
db.products.createIndex({ "embedding_vector": "2dsphere" })
```

### API Caching

```python
from redis import Redis
from functools import wraps
import json

redis = Redis(host='localhost', port=6379)

def cache_result(ttl=3600):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            cache_key = f"{func.__name__}:{str(args)}:{str(kwargs)}"
            cached = redis.get(cache_key)
            if cached:
                return json.loads(cached)
            result = await func(*args, **kwargs)
            redis.setex(cache_key, ttl, json.dumps(result))
            return result
        return wrapper
    return decorator
```

### Image Optimization

```bash
# Compress images during scraping
pip install Pillow

# In pipeline
from PIL import Image
import io

def compress_image(image_url):
    response = requests.get(image_url)
    img = Image.open(io.BytesIO(response.content))
    img.thumbnail((300, 300))
    return img
```

---

## Scaling Strategy

### Horizontal Scaling
- Add multiple API instances behind load balancer
- Use sticky sessions if needed
- Scale to 5-10 instances during peak

### Vertical Scaling
- Upgrade machine: 2GB → 4GB RAM
- Upgrade CPU: 1x → 2x cores
- Upgrade storage: SSD for better I/O

### Database Scaling
- Sharding: Partition by store
- Replication: Primary + 2 replicas
- Backup servers for failover

---

## Disaster Recovery Plan

### RTO/RPO Targets
- **RTO** (Recovery Time Objective): 1 hour
- **RPO** (Recovery Point Objective): 15 minutes

### Failover Procedure

1. Monitor detects failure
2. Automated DNS failover to backup region
3. Database replication catches up
4. Traffic redirected to healthy instances
5. Incident report generated

### Rollback Plan

```bash
# If deployment causes issues:
docker-compose rollback <service> <version>

# Or manually:
git checkout <previous-tag>
docker-compose up -d --build
```

---

## Security Hardening

### Environment Variables
```bash
# Never commit secrets
MONGODB_PASSWORD=<secure-password>
API_SECRET_KEY=<random-256-char-string>
JWT_SECRET=<random-256-char-string>
```

### API Security

```python
# Rate limiting
from slowapi import Limiter
limiter = Limiter(key_func=get_remote_address)

@router.get("/outfits/search")
@limiter.limit("100/minute")
async def search_outfits(vibe: str):
    pass

# CORS
from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],
    allow_methods=["GET", "POST"],
)

# JWT Authentication
from fastapi.security import HTTPBearer
security = HTTPBearer()

@router.get("/admin/refresh")
async def refresh_products(credentials = Depends(security)):
    # Verify credentials
    pass
```

### Database Security

```mongodb
# Create admin user
db.createUser({
  user: "admin",
  pwd: passwordPrompt(),
  roles: ["root"]
})

# Enable authentication
mongod --auth

# Create API user (read-only)
db.createUser({
  user: "api_user",
  pwd: passwordPrompt(),
  roles: [{ role: "read", db: "fashion_outfit_db" }]
})
```

---

## Monitoring Dashboard

Create dashboard in Grafana:

```json
{
  "dashboard": {
    "title": "Fashion Outfit Generator",
    "panels": [
      {
        "title": "API Response Time",
        "targets": [
          "histogram_quantile(0.95, outfit_search_duration_seconds)"
        ]
      },
      {
        "title": "Error Rate",
        "targets": ["rate(http_requests_total{status=~'5..'}[5m])"]
      },
      {
        "title": "Database Queries/sec",
        "targets": ["rate(mongodb_queries_total[1m])"]
      }
    ]
  }
}
```

---

## Cost Estimation

### AWS Deployment
- EC2 (t3.medium): $30/month
- RDS MongoDB: $50/month
- S3 + CloudFront: $10/month
- Data transfer: $5/month
- **Total**: ~$100/month (for 100k requests/day)

### Docker Swarm
- 3x servers (DigitalOcean): $60/month
- Database backup: $5/month
- **Total**: ~$65/month

---

## Support & Monitoring

- Setup PagerDuty for alerts
- Configure Slack notifications
- Maintain runbook for common issues
- Schedule on-call rotations
- Monthly capacity planning reviews

---

## Conclusion

Your app is now ready for production! Deploy using any of these methods and scale as needed.
