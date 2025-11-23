#!/bin/bash
# Simple script to run the depression detection project

cd "$(dirname "$0")"
source bin/activate
python depression_detection.py

