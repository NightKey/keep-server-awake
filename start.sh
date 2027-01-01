#!/usr/bin/env bash

cd "$(dirname "$0")" || exit

#If venv doesn't exist, create venv and install dependencies.
if ! [ -d venv ]
then
    echo "venv doesn't exist, creating venv."
    python -m virtualenv venv
fi

if ! [ -d venv ]
then
    echo "Installing python virtualenv"
    python -m pip install virtualenv
    python -m virtualenv venv
fi

#If not in venv, activate venv.
if [[ "$VIRTUAL_ENV" = "" ]]
then
    source venv/bin/activate
fi

python -m ensurepip --upgrade
pip install -r requirements.txt --upgrade
echo "Starting main"
python main.py
deactivate