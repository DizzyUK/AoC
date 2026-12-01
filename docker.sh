#!/bin/bash
# Usage: ./docker.sh <year> <day>
# Runs a day's solution in the same image aocbench uses, picking the
# runtime from whichever scenario file the day contains.

set -eo pipefail

if [ $# -lt 2 ]; then
    echo "Usage: $0 <year> <day>" >&2
    exit 1
fi

YEAR="$1"
# 10# forces base 10 so days like "08"/"09" aren't read as octal
DAY=$(printf %02d "$((10#$2))")
DIR="$YEAR/$DAY"

if [ -f "$DIR/scenario.py" ]; then
    IMAGE=python:3.15
    CMD="python scenario.py"
elif [ -f "$DIR/scenario.ps1" ]; then
    IMAGE=mcr.microsoft.com/powershell
    CMD="pwsh -command ./scenario.ps1"
else
    echo "No scenario.py or scenario.ps1 in $DIR" >&2
    exit 1
fi

docker run --rm -i -v "$(pwd)":/code -w "/code/$DIR" "$IMAGE" bash -c "time $CMD"
