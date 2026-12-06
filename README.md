# Lab 07 — AI-Enabled CI Pipeline

## Requirements
Python 3.12, Git, GitHub account and GitHub CLI (`gh auth login`). Docker Desktop is needed for Jenkins.

## Windows PowerShell (VS Code terminal)
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python ml/generate_history.py
python ml/train.py
python ml/flaky.py
python -m pytest tests -v
python -m pytest tests -m core -v
flake8 app tests ml perf --max-line-length 100
python -m perf.measure perf/baseline.json
python -m perf.measure perf/current.json
python perf/perf_gate.py
```
If activation is blocked: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`

## macOS / Linux
```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python ml/generate_history.py
python ml/train.py
python ml/flaky.py
python -m pytest tests -v
python -m pytest tests -m core -v
flake8 app tests ml perf --max-line-length 100
python -m perf.measure perf/baseline.json
python -m perf.measure perf/current.json
python perf/perf_gate.py
```

## Publish to GitHub
```bash
git init -b main
git add .
git commit -m "Initial AI CI lab"
gh repo create ai-ci-lab --public --source=. --push
```
If the repository was created on GitHub first:
```bash
git remote add origin https://github.com/YOUR-USERNAME/ai-ci-lab.git
git push -u origin main
```
Replace `YOUR-USERNAME` with your GitHub username. Never share passwords or tokens.

## GitHub PR demonstration
Create a small-change PR:
```bash
git switch -c feature/small-change
echo "# small note" >> tests/test_orders.py
git add tests/test_orders.py
git commit -m "Small test note"
git push -u origin feature/small-change
gh pr create --fill
```
For the second PR, start from updated main and make a larger change. Inspect the risk comment and Actions summary. Risk labels depend on the trained synthetic model and actual diff, so LOW/HIGH are not guaranteed for arbitrary PRs. Configure required checks `risk`, `test`, `perf` in repository Settings after the first workflow run.

## Jenkins
```bash
docker build -f Dockerfile.jenkins -t jenkins-python .
docker run -d --name jenkins -p 8080:8080 -v jenkins_home:/var/jenkins_home jenkins-python
docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```
Open http://localhost:8080, enter the password, install suggested plugins, then New Item > Multibranch Pipeline. Add the Git repository URL as Branch Source, Save, and Scan Multibranch Pipeline Now. Public GitHub repo can be cloned without credentials; private repos need credentials configured in Jenkins.

## Screenshots for submission
Capture real screenshots from your own runs:
- VS Code terminal: full tests and core tests passing
- ML metrics for both models and `quarantine.txt`
- GitHub Actions LOW and HIGH PR summaries
- PR comments showing LOW and HIGH risk
- GitHub repository and workflow run URLs
- Jenkins passing build stages and archived artifacts
- Jenkins failing build/console if required by the instructor

Use Win+Shift+S on Windows. Save images in `screenshots/`. This package does not create fake screenshots or publish/authenticate external accounts for you.

## Notes
Synthetic ML history is for lab demonstration, not production use. Performance results vary by machine. Thresholds can be configured with `P95_LIMIT_PERCENT`, `P99_LIMIT_PERCENT`, and `MEMORY_LIMIT_PERCENT`.

