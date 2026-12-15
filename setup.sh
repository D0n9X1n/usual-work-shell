#!/bin/bash

echo "Let's install the usual work shell"
chmod +x ./scripts/*.sh || exit "$?"
sudo cp -rf ./scripts/* /usr/local/bin/ || exit "$?"
echo "Finish install ok"
