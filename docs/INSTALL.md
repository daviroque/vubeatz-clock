# Installation on Raspberry Pi

These instructions target Raspberry Pi OS.

## 1. Clone
~~~sh
sudo apt update
sudo apt install -y git
git clone https://github.com/daviroque/vubeatz-clock.git
cd vubeatz-clock
~~~

## 2. Install
~~~sh
sudo bash scripts/install.sh
~~~

The script installs build dependencies, creates a virtual environment in /opt/vubeatz-clock and enables the systemd service.

## 3. Open
Run hostname -I and open http://<IP-DO-PI>:8080 from a device on the same trusted network.

## Service commands
~~~sh
sudo systemctl status vubeatz-clock
sudo journalctl -u vubeatz-clock -f
sudo systemctl restart vubeatz-clock
~~~

The service starts with the clock stopped. Port 8080 has no authentication in this milestone; keep it on a trusted LAN. A powered USB hub is recommended for multiple bus-powered devices.
