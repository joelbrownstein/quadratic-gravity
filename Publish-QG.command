#!/bin/bash
set -eu
cd "$(dirname "$0")/community"
python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3,11) else "Install Python 3.11 or newer from python.org")'
python3 -m unittest -q
python3 bridge.py launch "$@"
