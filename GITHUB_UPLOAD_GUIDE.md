# First GitHub upload — TestGenAI

## Option A: GitHub website (no terminal required)

1. Sign in to https://github.com and select **New repository**.
2. Set repository name to **TestGenAI**, visibility to **Public**, and leave *Add a README* unchecked.
3. Click **Create repository**.
4. In the new repository, choose **uploading an existing file**. Upload the contents of this folder, preserving `code/`, `data/`, `results/`, `.env.example`, and the root `README.md` and `requirements.txt`. GitHub's browser upload may require dragging the folders into the upload area; if folder upload is inconvenient, use Option B.
5. Commit the files. Verify the directory structure on GitHub.

## Option B: Git command line (recommended)

In a terminal, change into the unzipped `TestGenAI_GitHub_Ready` directory, then run:

```bash
git init
git branch -M main
git add .
git status
git commit -m "Initial TestGenAI capstone prototype"
git remote add origin https://github.com/YOUR-USERNAME/TestGenAI.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your own GitHub username. You may need to authenticate through your GitHub credential manager or a personal access token; do not place a token in the repository or chat.

## Before publishing

- Confirm no real credentials, private requirements, or personal data are present.
- Review the README's AI-use disclosure and document the work you personally verified or changed.
- Run `cd code && python -m pytest -q tests` and confirm the result on your machine.
- Ensure the actual repository URL appears on the final report cover page.
- Download the **GitHub-generated** ZIP for the final Blackboard submission.
