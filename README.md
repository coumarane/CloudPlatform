# CloudPlatform

## Prerequisites
- Python 3.13+ and virtualenv
- Postgres (defaults: host localhost, port 5434, db devops_platform, user devops_user, password devops_password)
- Node (optional) if you want to rebuild Tailwind assets
- Docker or Podman (optional) to run Postgres locally

## Setup
1) Create/activate venv and install deps:
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2) Configure env vars: copy `.env` and adjust if needed:
```
FLASK_ENV=development
DATABASE_URL=postgresql://devops_user:devops_password@localhost:5434/devops_platform
SECRET_KEY=dev-secret-key-change-in-production
```

3) Database migrations:
```bash
flask db upgrade
```

4) Seed sample data (drops/recreates tables, seeds users + demo data):
```bash
python scripts/seed_data.py
```

Users seeded (password `password123`):
- admin@example.com
- ops@example.com
- viewer@example.com

## Run the app
```bash
source venv/bin/activate
python run.py
```
App runs on http://localhost:5001. Login at `/auth/login` with seeded users.

## Run Postgres locally (Docker/Podman)
Using Docker Compose:
```bash
docker-compose up -d db
```

Using raw Docker:
```bash
docker run -d \
  --name cloudplatform-db \
  -e POSTGRES_USER=devops_user \
  -e POSTGRES_PASSWORD=devops_password \
  -e POSTGRES_DB=devops_platform \
  -p 5434:5432 \
  -v postgres_data:/var/lib/postgresql/data \
  postgres:15
```

Using Podman (rootless):
```bash
podman run -d \
  --name cloudplatform-db \
  -e POSTGRES_USER=devops_user \
  -e POSTGRES_PASSWORD=devops_password \
  -e POSTGRES_DB=devops_platform \
  -p 5434:5432 \
  -v postgres_data:/var/lib/postgresql/data:Z \
  docker.io/library/postgres:15
```

Stop/remove container:
```bash
docker stop cloudplatform-db && docker rm cloudplatform-db
# or
podman stop cloudplatform-db && podman rm cloudplatform-db
```

Ensure `DATABASE_URL` matches the exposed port (5434) and credentials.

## Frontend assets
Tailwind is pulled from CDN for now. If you want to rebuild local CSS:
```bash
npm install
npm run build
```
Outputs to `app/static/css/output.css`.

## Notes
- All routes are protected; unauthenticated users see only the login page.
- JWT access/refresh tokens are issued on login and stored in HTTP-only cookies.
- `flask db upgrade` will skip creating the `user` table if it already exists (migration `b3f6ef90b6d1`).
