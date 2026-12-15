#!/bin/bash

Way="$(dirname "$(realpath "${BASH_SOURCE[0]}")")"

cd "$Way"

source "venv/bin/activate"

N=$(( $(cat counter.txt) +1))

echo "$N"> counter.txt

Path="/$PWD/media/$N.png"

spectacle -b -n -r -o "$Path"

python interface.py
