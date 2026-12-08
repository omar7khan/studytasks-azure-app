# StudyTasks – Flask Web App on Azure App Service

A simple student task manager built with Python Flask, deployed to Azure App Service using GitHub Actions (CI/CD).

## Pages
- **Home** – welcome page with task statistics
- **Tasks** – add, complete and delete tasks
- **About** – project and deployment details

## Run locally
```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Deployment
Azure App Service (Linux, Python 3.12). Every push to `main` triggers the GitHub Actions workflow in `.github/workflows/`, which builds and deploys the app automatically.

**Live URL:** https://YOUR-APP-NAME.azurewebsites.net
