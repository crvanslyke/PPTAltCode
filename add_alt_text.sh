#!/bin/bash

# Get the directory where the script is located
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Activate the virtual environment
source "$DIR/venv/bin/activate"

# Run the python script with the provided arguments
# Using python3 as requested
python3 "$DIR/analyze_ppt.py" "$@"

# Deactivate is optional as the script ends, but good practice if sourced
deactivate
