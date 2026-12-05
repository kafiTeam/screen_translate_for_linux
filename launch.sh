#!bin/bash

cd "$PWD"

N=$(( $(cat counter.txt) +1))

echo "$N"> counter.txt

spectacle -b -n -r -o "$PWD/media/$N.png"

python interface.py
