# ci-pipeline

A Jenkins declarative pipeline that lints, tests, measures coverage, runs a security scan and deploys a tiny Python app on every build. The app is just `greet()` in `app.py`; the pipeline around it is the point.

## Stages

The `Jenkinsfile` runs on a Windows Jenkins agent (`bat` steps):

| Stage | What it runs |
|---|---|
| Setup | creates `venv` if it is missing and installs `requirements.txt` |
| Lint | `flake8 app.py` |
| Test | `pytest` (`tests/test_app.py`) |
| Coverage | `coverage run -m pytest`, prints the report and archives `htmlcov/` as a build artifact |
| Security Scan | `bandit -r . -x ./venv` |
| Deploy | `python deploy.py`, which copies the app to `~/deployments/jenkins_project` and imports the deployed copy to check it runs |

The workspace is cleaned after every build (`cleanWs()` in `post`).

On my Jenkins runs, all six stages passed in about 3 minutes, coverage was 82% (the uncovered lines are the two `if __name__ == "__main__"` blocks) and bandit reported no issues.

## Run it locally

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
flake8 app.py
pytest
python deploy.py            # or: python deploy.py <target-folder>
```

In Jenkins, create a Pipeline job that reads the script from SCM with the script path `ci-pipeline/Jenkinsfile`. It needs the Git and Pipeline plugins.
