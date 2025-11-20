#!/usr/bin/env bash
cd "$HOME"

NODE_BINARY_NAME="node-v16.13.0-linux-x64"
echo "system = $(uname -s) - $(uname -p)"
curl -O "https://nodejs.org/dist/v16.13.0/${NODE_BINARY_NAME}.tar.gz"
tar -xf "${NODE_BINARY_NAME}.tar.gz"
rm "${NODE_BINARY_NAME}.tar.gz"
mv $NODE_BINARY_NAME node

export PATH="$PATH:$HOME/node/bin"

echo Install Appium
npm install -g appium@2.0.1
echo Install UiAutomator2 via appium
appium driver install uiautomator2@5.0.0
npm install -g appium-adb@12.6.0
appium driver install chromium

wget https://chromedriver.storage.googleapis.com/113.0.5672.63/chromedriver_linux64.zip
unzip chromedriver_linux64.zip
chmod +x chromedriver

node -v