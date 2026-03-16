#!/bin/bash

echo "Initializing AI project structure..."

# =====================
# Folder structure
# =====================

mkdir -p src
mkdir -p src/utils
mkdir -p src/services
mkdir -p src/models

mkdir -p scripts
mkdir -p notebooks
mkdir -p data/raw
mkdir -p data/processed
mkdir -p models
mkdir -p logs
mkdir -p tests


# =====================
# Base python files
# =====================

touch src/main.py
touch src/config.py


# =====================
# .gitignore
# =====================

cat <<EOF > .gitignore
# Python
__pycache__/
*.pyc
*.pyo
*.pyd

# Virtual env
venv/
.env

# Data
data/
models/

# Logs
logs/

# Jupyter
.ipynb_checkpoints/

# OS
.DS_Store
Thumbs.db

# Tokens / credentials
token.pkl
credentials.json
EOF


# =====================
# ENV example
# =====================

cat <<EOF > .env.example
OPENAI_API_KEY=
TELEGRAM_BOT_TOKEN=
TELEGRAM_CHAT_ID=
EOF


# =====================
# requirements
# =====================

cat <<EOF > requirements.txt
openai
python-dotenv
requests
google-api-python-client
google-auth-httplib2
google-auth-oauthlib
EOF


# =====================
# README
# =====================

cat <<EOF > README.md
# AI Project

## Setup

Create virtual environment

\`\`\`
python -m venv venv
source venv/bin/activate
\`\`\`

Install dependencies

\`\`\`
pip install -r requirements.txt
\`\`\`

Create env file

\`\`\`
cp .env.example .env
\`\`\`
EOF


# =====================
# main.py template
# =====================

cat <<EOF > src/main.py
from dotenv import load_dotenv
import os

load_dotenv()

def main():
    print("AI project started")

if __name__ == "__main__":
    main()
EOF


# =====================
# config template
# =====================

cat <<EOF > src/config.py
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
EOF


echo "AI project structure created."

echo "Creating conda environment..."

conda env create -f environment.yml

echo "Environment created."

echo "Activate it with:"
echo "conda activate ai-bot"