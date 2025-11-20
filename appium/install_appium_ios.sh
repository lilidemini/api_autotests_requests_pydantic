#!/usr/bin/env bash

NODE_ROOT=$1

if [ ! -d "$NODE_ROOT" ]; then
    mkdir "$NODE_ROOT"
fi

cd "$NODE_ROOT"

if [ ! -e "$NODE_ROOT/node" ]; then
    NODE_BINARY_NAME="node-v18.14.2-darwin-arm64"
    if [ "$(uname -p)" != "arm" ]; then
      NODE_BINARY_NAME="node-v18.14.2-darwin-x64"
    fi

    curl -O "https://nodejs.org/dist/v18.14.2/${NODE_BINARY_NAME}.tar.gz"
    tar -xf "${NODE_BINARY_NAME}.tar.gz"
    rm "${NODE_BINARY_NAME}.tar.gz"
    mv $NODE_BINARY_NAME node

fi
export PATH="$PATH:$NODE_ROOT/node/bin/"
npm install -g appium@2.0.1
appium driver install xcuitest
