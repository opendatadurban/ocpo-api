#!/bin/bash

set -e

echo "====================================="
echo "🚀 Starting EC2 Docker Setup Script"
echo "====================================="

# ----------------------------
# INPUTS
# ----------------------------
# read -p "Enter Git Username: " GIT_USER
# read -s -p "Enter Git Token (PAT): " GIT_TOKEN
# echo ""
read -p "Enter Git Repo URL (e.g. https://github.com/org/repo.git): " REPO_URL

PROJECT_DIR="app"
# ----------------------------
# SYSTEM UPDATE
# ----------------------------
echo "📦 Updating system packages..."
# Wait for automatic background updates to finish first
sudo systemctl stop unattended-upgrades || true

# Force non-interactive mode to prevent "Purple Screen" hangs
export DEBIAN_FRONTEND=noninteractive

sudo apt-get update -y
# sudo apt-get upgrade -y

# ----------------------------
# INSTALL REQUIRED PACKAGES
# ----------------------------
echo "📦 Installing prerequisites..."
sudo apt-get install -y ca-certificates curl gnupg lsb-release git

# ----------------------------
# INSTALL DOCKER
# ----------------------------
echo "🐳 Installing Docker..."

sudo install -m 0755 -d /etc/apt/keyrings

curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg

echo \
"deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] \
https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | \
sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

sudo apt-get update -y

sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# ----------------------------
# ENABLE DOCKER
# ----------------------------
echo "🔧 Enabling Docker service..."
sudo systemctl enable docker
sudo systemctl start docker

# Add ubuntu user to docker group
sudo usermod -aG docker $USER || true

# ----------------------------
# VERIFY INSTALLATION
# ----------------------------
echo "🔍 Verifying Docker installation..."

if docker --version && docker compose version; then
    echo "✅ Docker installed successfully"
else
    echo "❌ Docker installation failed"
    exit 1
fi

# ----------------------------
# CLONE REPO
# ----------------------------
echo "📥 Cloning repository..."

# AUTH_REPO_URL="https://${GIT_USER}:${GIT_TOKEN}@${REPO_URL}"
AUTH_REPO_URL="${REPO_URL}"

git clone "$AUTH_REPO_URL" "$PROJECT_DIR"

cd "$PROJECT_DIR"

echo "✅ Repository cloned successfully"

# ----------------------------
# ENV SETUP
# ----------------------------
if [ -f ".env.example" ]; then
    echo "⚙️ Creating .env file from .env.example"
    cp .env.example .env
    echo "✅ .env file created"
else
    echo "⚠️ No .env.example found, skipping .env creation"
fi

# ----------------------------
# ALEMBIC SETUP
# ----------------------------
echo "⚙️ Creating src/alembic.ini..."

# Ensure the directory exists
mkdir -p src

cat <<EOF > src/alembic.ini
[alembic]
script_location = app/alembic

prepend_sys_path = .

[loggers]
keys = root,sqlalchemy,alembic

[handlers]
keys = console

[formatters]
keys = generic

[logger_root]
level = WARNING
handlers = console
qualname =

[logger_sqlalchemy]
level = WARNING
handlers =
qualname = sqlalchemy.engine

[logger_alembic]
level = INFO
handlers =
qualname = alembic

[handler_console]
class = StreamHandler
args = (sys.stderr,)
level = NOTSET
formatter = generic

[formatter_generic]
format = %(levelname)-5.5s [%(name)s] %(message)s
datefmt = %H:%M:%S
EOF

echo "✅ src/alembic.ini created"

# ----------------------------
# RUN DOCKER COMPOSE
# ----------------------------
echo "🚀 Starting application with Docker Compose..."

sudo docker compose --profile dev up --build -d

echo "====================================="
echo "🎉 Deployment Completed Successfully!"
echo "====================================="
echo "App should now be running."
