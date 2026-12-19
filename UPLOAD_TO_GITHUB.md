# Publish this project on GitHub

## Option A: Browser upload

1. Sign in to GitHub and create a repository named `windows-screenshot-hotkey`.
2. Choose public or private visibility. **Do not initialize** the repository with a README, .gitignore, or license; they can be added locally when you're ready.
3. Extract `windows-screenshot-hotkey.zip` on your computer.
4. On the new GitHub repository, select **Add file > Upload files**.
5. Upload `README.md`, `windows_screenshot_hotkey.py`, `requirements.txt`, `.gitignore`, and `UPLOAD_TO_GITHUB.md` (from the extracted folder).
6. Enter a commit message such as `Initial commit: Windows screenshot hotkey` and select **Commit changes**.

## Option B: Git command line

Create an empty repository on GitHub named `windows-screenshot-hotkey`, then in a terminal inside the extracted project folder:

```powershell
git init -b main
git add .
git commit -m "Initial commit: Windows screenshot hotkey"
git remote add origin https://github.com/YOUR_USERNAME/windows-screenshot-hotkey.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username. GitHub authentication may be required.

### Note

The project package is prepared for upload, but these steps must be completed from an authenticated GitHub account.
