# Avvio rapido — smart-scheduler

Questo file riunisce tutte le istruzioni essenziali per installare e lanciare i microservizi localmente o con Docker.

Prerequisiti
- Python 3.10+
- Git Bash / WSL / Linux / macOS (script bash)
- Docker & Docker Compose (opzionale, consigliato per container)

1) Posizione del progetto
- Apri una shell e vai nella root:
  cd /mnt/e/Sviluppo/Development/smart-scheduler/fastapi-microservices
  (su Windows con Git Bash o WSL)  
  oppure
  cd "e:\Sviluppo\Development\smart-scheduler\fastapi-microservices" (PowerShell/CMD)

2) Avvio automatico (script bash)
- Rendi eseguibile e lancia lo script che installa le dipendenze e avvia i servizi in background:
  chmod +x install.sh
  ./install.sh

- Se vuoi usare Docker Compose invece:
  ./install.sh --docker
  (o direttamente: docker-compose up --build)

Cosa fa lo script:
- crea virtualenv (.venv)
- installa pacchetti per ciascun servizio
- crea file .env di default se mancanti
- avvia i servizi con uvicorn su porte:
  - data_service:     http://localhost:8000
  - planner_service:  http://localhost:8010
  - predictor_service:http://localhost:8020
  - notifier_service: http://localhost:8030
- genera file di log in ./logs e salva i PIDs in .service_pids

3) Avvio manuale (sviluppo)
- Creare/attivare virtualenv (bash/WSL):
  python3 -m venv .venv
  source .venv/bin/activate

- Windows PowerShell:
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1

- Installare dipendenze (esempio):
  pip install fastapi uvicorn pydantic sqlalchemy psycopg2-binary httpx scikit-learn joblib jinja2 python-dotenv

- Avviare singoli servizi:
  .venv/bin/uvicorn data_service.app.main:app --reload --port 8000
  .venv/bin/uvicorn planner_service.app.main:app --reload --port 8010
  .venv/bin/uvicorn predictor_service.app.main:app --reload --port 8020
  .venv/bin/uvicorn notifier_service.app.main:app --reload --port 8030

4) Dataset — generazione e upload
- Generare dataset:
  python dataset/generate_dataset.py

- Caricare su data_service (assumendo service su localhost:8000):
  DATA_SERVICE_URL=http://localhost:8000 python dataset/upload_to_data_service.py

5) Verifiche e debug
- Swagger UI (Docs):
  - http://localhost:8000/docs
  - http://localhost:8010/docs
  - http://localhost:8020/docs
  - http://localhost:8030/docs

- Visualizzare log:
  tail -f logs/data_service.log
  tail -f logs/planner_service.log
  tail -f logs/predictor_service.log
  tail -f logs/notifier_service.log

6) Fermare i servizi avviati dallo script (bash)
- kill $(cat .service_pids) && rm .service_pids

- PowerShell (se i PIDs sono nel file .service_pids):
  Get-Content .service_pids | ForEach-Object { Stop-Process -Id [int]$_ -Force } ; Remove-Item .service_pids

7) Testing
- Eseguire pytest nei singoli servizi:
  cd data_service && pytest -q
  cd planner_service && pytest -q
  cd predictor_service && pytest -q
  cd notifier_service && pytest -q

8) Variabili d'ambiente utili (file .env nella cartella del servizio)
- data_service: DATABASE_URL (es. sqlite:///./data.db oppure postgres://user:pass@db:5432/db)
- planner_service: DATA_SERVICE_URL (es. http://localhost:8000)
- predictor_service: MODEL_PATH, RANDOM_SEED
- notifier_service: WEBHOOK_URL

Note rapide
- In produzione usare Docker Compose e migrazioni DB (Alembic) al posto di create_all.
- notifier_service memorizza notifiche in memoria (MVP).
- Se lo script fallisce su `python3`, sostituire con `python` nella shell Windows.

Se vuoi posso aggiungere un equivalente PowerShell script per Windows nativo.
```// filepath: e:\Sviluppo\Development\smart-scheduler\fastapi-microservices\LAUNCH.md
# Avvio rapido — smart-scheduler

Questo file riunisce tutte le istruzioni essenziali per installare e lanciare i microservizi localmente o con Docker.

Prerequisiti
- Python 3.10+
- Git Bash / WSL / Linux / macOS (script bash)
- Docker & Docker Compose (opzionale, consigliato per container)

1) Posizione del progetto
- Apri una shell e vai nella root:
  cd /mnt/e/Sviluppo/Development/smart-scheduler/fastapi-microservices
  (su Windows con Git Bash o WSL)  
  oppure
  cd "e:\Sviluppo\Development\smart-scheduler\fastapi-microservices" (PowerShell/CMD)

2) Avvio automatico (script bash)
- Rendi eseguibile e lancia lo script che installa le dipendenze e avvia i servizi in background:
  chmod +x install.sh
  ./install.sh

- Se vuoi usare Docker Compose invece:
  ./install.sh --docker
  (o direttamente: docker-compose up --build)

Cosa fa lo script:
- crea virtualenv (.venv)
- installa pacchetti per ciascun servizio
- crea file .env di default se mancanti
- avvia i servizi con uvicorn su porte:
  - data_service:     http://localhost:8000
  - planner_service:  http://localhost:8010
  - predictor_service:http://localhost:8020
  - notifier_service: http://localhost:8030
- genera file di log in ./logs e salva i PIDs in .service_pids

3) Avvio manuale (sviluppo)
- Creare/attivare virtualenv (bash/WSL):
  python3 -m venv .venv
  source .venv/bin/activate

- Windows PowerShell:
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1

- Installare dipendenze (esempio):
  pip install fastapi uvicorn pydantic sqlalchemy psycopg2-binary httpx scikit-learn joblib jinja2 python-dotenv

- Avviare singoli servizi:
  .venv/bin/uvicorn data_service.app.main:app --reload --port 8000
  .venv/bin/uvicorn planner_service.app.main:app --reload --port 8010
  .venv/bin/uvicorn predictor_service.app.main:app --reload --port 8020
  .venv/bin/uvicorn notifier_service.app.main:app --reload --port 8030

4) Dataset — generazione e upload
- Generare dataset:
  python dataset/generate_dataset.py

- Caricare su data_service (assumendo service su localhost:8000):
  DATA_SERVICE_URL=http://localhost:8000 python dataset/upload_to_data_service.py

5) Verifiche e debug
- Swagger UI (Docs):
  - http://localhost:8000/docs
  - http://localhost:8010/docs
  - http://localhost:8020/docs
  - http://localhost:8030/docs

- Visualizzare log:
  tail -f logs/data_service.log
  tail -f logs/planner_service.log
  tail -f logs/predictor_service.log
  tail -f logs/notifier_service.log

6) Fermare i servizi avviati dallo script (bash)
- kill $(cat .service_pids) && rm .service_pids

- PowerShell (se i PIDs sono nel file .service_pids):
  Get-Content .service_pids | ForEach-Object { Stop-Process -Id [int]$_ -Force } ; Remove-Item .service_pids

7) Testing
- Eseguire pytest nei singoli servizi:
  cd data_service && pytest -q
  cd planner_service && pytest -q
  cd predictor_service && pytest -q
  cd notifier_service && pytest -q

8) Variabili d'ambiente utili (file .env nella cartella del servizio)
- data_service: DATABASE_URL (es. sqlite:///./data.db oppure postgres://user:pass@db:5432/db)
- planner_service: DATA_SERVICE_URL (es. http://localhost:8000)
- predictor_service: MODEL_PATH, RANDOM_SEED
- notifier_service: WEBHOOK_URL

Note rapide
- In produzione usare Docker Compose e migrazioni DB (Alembic) al posto di create_all.
- notifier_service memorizza notifiche in memoria (MVP).
- Se lo script fallisce su `python3`, sostituire con `python` nella shell Windows.

Se vuoi posso aggiungere un equivalente PowerShell script per Windows nativo.