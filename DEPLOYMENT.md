# ETS2 Controller - Deployment Guide

## Development Setup

### Prerequisites
- Node.js 18+ (https://nodejs.org/)
- Python 3.8+ (https://python.org/)
- npm or yarn package manager

### Local Development

1. **Navigate to project directory:**
   ```bash
   cd ets2-controller
   ```

2. **Install frontend dependencies:**
   ```bash
   npm install
   ```

3. **Start development server:**
   ```bash
   npm run dev
   ```
   Access at: `http://localhost:5173`

4. **In another terminal, start the WebSocket server:**
   ```bash
   pip install websockets
   python websocket_server.py
   ```
   Server at: `ws://localhost:8000`

## Production Deployment

### Build the Frontend

```bash
npm run build
```

This creates an optimized build in the `dist/` directory.

### Deploy Frontend

#### Option 1: Vercel (Recommended)
```bash
npm install -g vercel
vercel
```

#### Option 2: Netlify
```bash
npm install -g netlify-cli
netlify deploy --prod --dir dist
```

#### Option 3: GitHub Pages
```bash
npm run build
git add dist/
git commit -m "Deploy"
git push
```

#### Option 4: Docker
```dockerfile
FROM node:18-alpine as builder
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=builder /app/dist /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

### Deploy Backend

#### Option 1: Local Server
1. Install Python dependencies:
   ```bash
   pip install websockets
   ```

2. Run the server:
   ```bash
   python websocket_server.py
   ```

#### Option 2: Cloud Server (AWS, Linode, etc.)
1. SSH into your server
2. Clone the repository
3. Install Python and websockets
4. Run with a process manager (systemd, supervisor, etc.)

#### Option 3: Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY websocket_server.py .
EXPOSE 8000
CMD ["python", "websocket_server.py"]
```

#### Option 4: Systemd Service
Create `/etc/systemd/system/ets2-controller.service`:
```ini
[Unit]
Description=ETS2 Controller WebSocket Server
After=network.target

[Service]
Type=simple
User=pi
WorkingDirectory=/home/pi/ets2-controller
ExecStart=/usr/bin/python3 /home/pi/ets2-controller/websocket_server.py
Restart=on-failure
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Then:
```bash
sudo systemctl enable ets2-controller
sudo systemctl start ets2-controller
```

## Configuring Remote Access

### WebSocket Server Address

For remote control, update the server address in `src/App.jsx`:

```javascript
// Line 18 - Change from:
wsRef.current = new WebSocket('ws://localhost:8000')

// To your server IP/domain:
wsRef.current = new WebSocket('ws://your-server-ip:8000')
// Or with domain:
wsRef.current = new WebSocket('ws://your-domain.com:8000')
```

### SSL/TLS Certificates (WSS)

For secure WebSocket connections (wss://), use nginx reverse proxy:

```nginx
server {
    listen 443 ssl;
    server_name your-domain.com;

    ssl_certificate /path/to/certificate.crt;
    ssl_certificate_key /path/to/private.key;

    location / {
        proxy_pass http://localhost:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
    }
}
```

Update JavaScript:
```javascript
wsRef.current = new WebSocket('wss://your-domain.com')
```

## Performance Optimization

### Frontend
- Vite automatically minifies and optimizes the build
- Use `npm run preview` to test production build locally

### Backend
- Monitor CPU/memory usage
- Use async/await for non-blocking operations
- Consider load balancing for multiple clients

## Monitoring & Logs

### Frontend (Browser Dev Tools)
- Open DevTools (F12)
- Check Console for connection status and errors

### Backend Logs
```bash
# Run with logging
python websocket_server.py | tee server.log

# Or with timestamp
python websocket_server.py | while IFS= read -r line; do echo "[$(date +'%Y-%m-%d %H:%M:%S')] $line"; done
```

## Troubleshooting Deployment

### CORS Issues
- WebSockets don't use CORS directly
- Ensure firewall allows port 8000

### Connection Timeout
- Check network connectivity
- Verify server is running: `netstat -an | grep 8000`
- Check firewall: `sudo ufw allow 8000`

### SSL Certificate Issues
- Use Let's Encrypt: `sudo certbot certonly --standalone -d your-domain.com`
- Update paths in nginx config

## Security Considerations

1. **Firewall Rules**
   ```bash
   # Only allow from specific IPs
   sudo ufw allow from 192.168.1.0/24 to any port 8000
   ```

2. **Authentication** (optional)
   - Add token validation in `websocket_server.py`
   - Only accept messages from authenticated clients

3. **HTTPS/WSS**
   - Always use WSS in production
   - Use valid SSL certificates

4. **Rate Limiting**
   - Implement per-client message rate limiting
   - Prevent DoS attacks

## Scaling

For multiple users, consider:

1. **Connection Pool**
   - Handle multiple WebSocket connections

2. **Load Balancing**
   - Use nginx or HAProxy
   - Distribute connections across multiple servers

3. **Message Queue**
   - Use Redis for message broadcasting
   - Handle asynchronous updates

## Maintenance

### Updates
```bash
# Frontend
npm update
npm audit fix

# Backend
pip install --upgrade websockets
```

### Backups
- Regular backups of configuration
- Version control for code

### Monitoring
- Set up uptime monitoring (UptimeRobot, Grafana)
- Track error rates
- Monitor server resource usage

---

For more help, refer to the main README.md
