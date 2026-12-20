#!/bin/bash

source $HAF_PATH".env"

source "${HAF_PATH}.venv/bin/activate"
python3 $HAF_PATH"main.py"