
## rodar a aplicação:
'''
bash
uvicorn main:app --reload --port 8002


PYTHONPATH=. python -m uvicorn app.main:app --reload --port 8002



## criar o banco

docker run --name db_fast_api_zero_ate_deploy -p 5435:5432 -e POSTGRES_DB=db_fast_api_zero_ate_deploy -e POSTGRES_PASSWORD=1234 -d postgres


##  Checar se o banco estiver funcionando
python - <<'PY'
import sqlalchemy, psycopg
print("SQLAlchemy:", sqlalchemy.__version__)
print("psycopg OK")
PY
