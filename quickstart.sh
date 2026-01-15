#!/bin/bash

# 🚛 ETS2 Controller - Quick Start Script
# This script automates the complete setup and deployment

set -e

PROJECT_DIR="/home/ian-mabruk/steering/ets2-controller"
FRONTEND_DIR="$PROJECT_DIR/frontend-new/src"
BACKEND_DIR="$PROJECT_DIR/backend"

echo "🚛 ETS2 Controller - Quick Start"
echo "=================================="
echo ""

# Menu
echo "Choose what you want to do:"
echo "1. Run Locally (Development)"
echo "2. Deploy to GitHub"
echo "3. Build for Production"
echo "4. Run Diagnostics"
echo "5. Exit"
echo ""
read -p "Enter choice (1-5): " choice

case $choice in
  1)
    echo ""
    echo "🚀 Starting Local Development..."
    echo ""
    echo "⚠️  You need TWO terminal windows:"
    echo ""
    echo "Terminal 1 - Python Backend:"
    echo "  cd $BACKEND_DIR"
    echo "  pip install websockets pynput"
    echo "  python websocket_server.py"
    echo ""
    echo "Terminal 2 - React Frontend:"
    echo "  cd $FRONTEND_DIR"
    echo "  npm install"
    echo "  npm run dev"
    echo ""
    echo "Then open: http://localhost:5179"
    echo ""
    read -p "Press Enter to open backend instructions..."
    ;;
    
  2)
    echo ""
    echo "📤 Pushing to GitHub..."
    echo ""
    cd "$PROJECT_DIR"
    
    # Check if already on main branch
    current_branch=$(git rev-parse --abbrev-ref HEAD)
    if [ "$current_branch" != "main" ]; then
      echo "Renaming branch to 'main'..."
      git branch -M main
    fi
    
    echo "Pushing to GitHub..."
    git push -u origin main 2>&1 || {
      echo ""
      echo "❌ Push failed. You need a GitHub token:"
      echo "1. Go to https://github.com/settings/tokens/new"
      echo "2. Create token with 'repo' and 'workflow' scopes"
      echo "3. Copy the token (looks like ghp_xxxxx...)"
      echo "4. Run: git push -u origin main"
      echo "5. When prompted for password, paste the token"
      exit 1
    }
    
    echo ""
    echo "✅ Successfully pushed to GitHub!"
    echo "🌐 Visit: https://github.com/Ianmabruk/steering-game"
    ;;
    
  3)
    echo ""
    echo "📦 Building for Production..."
    echo ""
    cd "$FRONTEND_DIR"
    
    if [ ! -d "node_modules" ]; then
      echo "Installing dependencies..."
      npm install
    fi
    
    echo "Building..."
    npm run build
    
    echo ""
    echo "✅ Build complete!"
    echo "📂 Production files in: $FRONTEND_DIR/dist"
    echo ""
    echo "Next steps:"
    echo "1. Install Netlify CLI: npm install -g netlify-cli"
    echo "2. Login: netlify login"
    echo "3. Deploy: netlify deploy --prod --dir dist"
    echo "4. Share the Netlify URL with friends!"
    ;;
    
  4)
    echo ""
    echo "🔧 Running Diagnostics..."
    echo ""
    cd "$BACKEND_DIR"
    
    if [ -f "test_ets2_controller.py" ]; then
      python3 test_ets2_controller.py 2>/dev/null || python test_ets2_controller.py
    else
      echo "❌ Diagnostics script not found"
    fi
    ;;
    
  5)
    echo "Goodbye! 👋"
    exit 0
    ;;
    
  *)
    echo "❌ Invalid choice"
    exit 1
    ;;
esac

echo ""
read -p "Press Enter to exit..."
