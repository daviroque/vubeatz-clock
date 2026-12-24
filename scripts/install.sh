#!/usr/bin/env bash
set -euo pipefail
APP_DIR="${APP_DIR:-/opt/vubeatz-clock}"
SERVICE_USER="${SUDO_USER:-$USER}"
if [[ $EUID -ne 0 ]]; then echo "Execute: sudo bash scripts/install.sh"; exit 1; fi
apt-get update
apt-get install -y python3 python3-venv python3-pip python3-dev build-essential libasound2-dev libjack-jackd2-dev git
mkdir -p "$APP_DIR"
if [[ -d .git ]]; then cp -a . "$APP_DIR/"; else echo "Execute a partir da pasta clonada do projeto."; exit 1; fi
python3 -m venv "$APP_DIR/.venv"
"$APP_DIR/.venv/bin/pip" install --upgrade pip
"$APP_DIR/.venv/bin/pip" install -r "$APP_DIR/requirements.txt"
install -m 0644 "$APP_DIR/systemd/vubeatz-clock.service" /etc/systemd/system/vubeatz-clock.service
sed -i "s|__APP_DIR__|$APP_DIR|g; s|__SERVICE_USER__|$SERVICE_USER|g" /etc/systemd/system/vubeatz-clock.service
usermod -aG audio "$SERVICE_USER" || true
systemctl daemon-reload
systemctl enable vubeatz-clock
systemctl restart vubeatz-clock
echo "Instalado. Acesse http://$(hostname -I | awk '{print $1}'):8080"
