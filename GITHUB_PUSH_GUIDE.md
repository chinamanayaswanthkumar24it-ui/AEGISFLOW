# Push AegisFlow AI to GitHub (Windows PowerShell)

This project is prepared for GitHub. The `.gitignore` excludes virtual environments, Python caches, local secrets, test coverage, build output, and common editor files.

## 1. Extract and open the project

Extract `AegisFlow-AI.zip`, open the extracted `AegisFlow-AI` folder in VS Code, then open Terminal > New Terminal.

Make sure the terminal is in the project root (the folder containing `app.py`):

```powershell
Get-Location
Get-ChildItem
```

## 2. Check what Git will upload

```powershell
git init
git status --short
git add .
git status
```

Check the staged files. You should not see `venv`, `.venv`, `__pycache__`, `.pytest_cache`, `.env`, or local database files.

If a secret was committed previously, adding it to `.gitignore` does not remove it from Git history. Rotate the exposed secret and remove the file from tracking before pushing.

## 3. Commit

```powershell
git commit -m "Initial commit - AegisFlow AI"
```

If Git asks you to configure your identity, use your own GitHub name and email:

```powershell
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

Then run the commit command again.

## 4. Create an empty GitHub repository

Create a repository at https://github.com/new. Name it `AegisFlow-AI`. Do not initialize it with a README, license, or `.gitignore` because this project already contains project files.

Copy the repository's HTTPS URL, then run (replace the example URL):

```powershell
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/AegisFlow-AI.git
git push -u origin main
```

If `origin` already exists, update it instead:

```powershell
git remote set-url origin https://github.com/YOUR-USERNAME/AegisFlow-AI.git
git push -u origin main
```

GitHub may open a browser window for authentication. Sign in there; do not paste your password or token into project files.

## If pushing is slow

- If `git add .` is slow, check that you opened the project root and that virtual environments are not inside it. The `.gitignore` prevents common generated folders from being staged.
- If `git push` is slow at `Writing objects`, run `git status` and `git count-objects -vH` after the command completes or is cancelled. Check for large files with:

  ```powershell
  Get-ChildItem -Recurse -File | Sort-Object Length -Descending | Select-Object -First 15 FullName, Length
  ```

- Do not upload virtual environments, model checkpoints, datasets, or generated archives unless they are required. Use Git LFS for genuinely necessary large binary assets.
- If the push was interrupted, you normally do not need to repeat `git add` or `git commit`. Check `git status`, then retry `git push -u origin main`.

## Run the application locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks activation, use `venv\Scripts\activate.bat` from Command Prompt, or run the Python executable in the virtual environment directly.
