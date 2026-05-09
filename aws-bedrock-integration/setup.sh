#!/bin/bash

set -e

echo "Creating virtual environment..."

py -m venv .venv

echo "Activating virtual environment..."

source .venv/Scripts/activate

echo "Upgrading pip..."

py -m pip install --upgrade pip

echo "Installing dependencies..."

pip install -r requirements.txt

echo "Setup completed."