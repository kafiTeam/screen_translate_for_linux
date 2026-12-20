#!/bin/bash

Way="$(dirname "$(realpath "${BASH_SOURCE[0]}")")"

cd "$Way"

source "venv/bin/activate"

N=$(( $(cat counter.txt) +1))

echo "$N"> counter.txt

spectacle -b -n -r -o "$PWD/media/$N.png"

python app/ui/interface.py