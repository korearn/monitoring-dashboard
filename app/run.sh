#!/bin/bash
# run.sh - Script para ejecutar la aplicación

echo "🔧 Activando virtual environment..."
source venv/bin/activate

echo "📦 Instalando dependencias..."
pip install -r requirements.txt

echo "🚀 Iniciando aplicación..."
python app.py
