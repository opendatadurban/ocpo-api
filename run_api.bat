cd /d C:\Users\svc-ocpomx\Documents\Repo\ocpo-api

set PYTHONPATH=C:\Users\svc-ocpomx\Documents\Repo\ocpo-api\src

C:\Users\svc-ocpomx\Documents\Repo\ocpo-api\venv\Scripts\python.exe -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 2