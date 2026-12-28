@echo off
cd /d "C:\Users\CH VAMSHI KRISHNA\OneDrive\Desktop\ecommerce_etl_pipeline"

call venv\Scripts\activate.bat

python main.py >> automation.log 2>&1

deactivate