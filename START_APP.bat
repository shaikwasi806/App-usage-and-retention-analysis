@echo off
echo Starting Nexus Pro Intelligence Backend...
start cmd /k "python -m uvicorn main:app --reload --port 8000"

python -c "import time; time.sleep(4)"

echo Starting Streamlit Dashboard...
start cmd /k "python -m streamlit run app.py"
