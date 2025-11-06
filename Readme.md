# 1. Create virtual environment

python -m venv nba
source venv/bin/activate # (Windows: venv\Scripts\activate)

# 2. Install dependencies

pip install pip install fastapi uvicorn psycopg2-binary python-dotenv pydantic pydantic-settings

# 3. Run API

uvicorn app.main:app --reload
