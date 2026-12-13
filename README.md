# Student Management System

A simple Flask and SQLite CRUD application used to demonstrate a DevOps workflow.

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run.py
```

Open http://localhost:5000.

## Run tests

```powershell
pytest -v
```

## Run with Docker Compose

```powershell
docker compose up --build -d
```

Open http://localhost:5000.

## Terraform

Run Terraform commands from the `terraform` directory. Build and apply the Docker image/container resources only after Docker Desktop is running.

## Ansible

Run the playbook from Ubuntu/WSL after installing Ansible:

```bash
ansible-playbook -i inventory.ini playbook.yml
```
