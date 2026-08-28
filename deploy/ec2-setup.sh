#!/bin/bash
# EC2 Setup Script for CX Agent
# Run as: sudo ./ec2-setup.sh
#
# This script installs all dependencies needed to run the CX Agent on Amazon Linux 2023

set -e

echo "=========================================="
echo "CX Agent EC2 Setup Script"
echo "=========================================="

# Check if running as root
if [ "$EUID" -ne 0 ]; then
    echo "Please run as root: sudo ./ec2-setup.sh"
    exit 1
fi

# Update system
echo "[1/8] Updating system packages..."
dnf update -y

# Install Docker
echo "[2/8] Installing Docker..."
dnf install -y docker
systemctl start docker
systemctl enable docker
usermod -aG docker ec2-user

# Install Docker Compose
echo "[3/8] Installing Docker Compose..."
DOCKER_COMPOSE_VERSION="v2.24.0"
curl -L "https://github.com/docker/compose/releases/download/${DOCKER_COMPOSE_VERSION}/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
chmod +x /usr/local/bin/docker-compose
ln -sf /usr/local/bin/docker-compose /usr/bin/docker-compose

# Install Nginx
echo "[4/8] Installing Nginx..."
dnf install -y nginx
systemctl enable nginx

# Install Python 3.11+ for Circuit auth daemon (runs on host)
echo "[5/8] Installing Python 3.11..."
dnf install -y python3.11 python3.11-pip

# Install Playwright system dependencies (for Circuit auth daemon on host)
echo "[6/8] Installing Playwright dependencies..."
dnf install -y \
    nss \
    nspr \
    atk \
    at-spi2-atk \
    cups-libs \
    libdrm \
    dbus-libs \
    libxkbcommon \
    at-spi2-core \
    libXcomposite \
    libXdamage \
    libXfixes \
    libXrandr \
    mesa-libgbm \
    alsa-lib \
    pango \
    cairo \
    liberation-fonts \
    google-noto-emoji-fonts

# Install pip packages for Circuit auth daemon
echo "[7/8] Installing Python packages for auth daemon..."
pip3.11 install playwright websocket-client requests
python3.11 -m playwright install chromium

# Create application directory structure
echo "[8/9] Creating directory structure..."
mkdir -p /opt/cx-agent
mkdir -p /opt/cx-agent/.circuit
mkdir -p /opt/cx-agent/kb
mkdir -p /opt/cx-agent/logs
chown -R ec2-user:ec2-user /opt/cx-agent

# Create log directory for Circuit auth
mkdir -p /var/log/cx-agent
chown ec2-user:ec2-user /var/log/cx-agent

# Create symlink so Circuit auth daemon writes to the right location
# The daemon writes to ~/.circuit/cookie by default
echo "[9/9] Setting up Circuit cookie symlink..."
mkdir -p /home/ec2-user/.circuit
ln -sf /opt/cx-agent/.circuit/cookie /home/ec2-user/.circuit/cookie 2>/dev/null || true
chown -R ec2-user:ec2-user /home/ec2-user/.circuit

echo ""
echo "=========================================="
echo "Setup complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Log out and back in (or run 'newgrp docker') to use Docker without sudo"
echo "2. Upload your application files to /opt/cx-agent/"
echo "3. Copy your .env file to /opt/cx-agent/cx-agent-main/.env"
echo "4. Copy Circuit cookie to /opt/cx-agent/.circuit/cookie"
echo "5. Run: cd /opt/cx-agent/cx-agent-main && ./build.sh && docker-compose -f docker-compose.prod.yml up -d"
echo ""
