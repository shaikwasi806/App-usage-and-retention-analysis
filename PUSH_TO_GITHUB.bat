@echo off
echo Initializing Git repository...
git init

echo.
echo Adding files (skipping virtual environment)...
git add .

echo.
echo Committing files...
git commit -m "Initial commit with full code and data"

echo.
echo Renaming branch to main...
git branch -M main

echo.
echo Adding GitHub remote...
git remote add origin https://github.com/shaikwasi806/App-usage-and-retention-analysis.git

echo.
echo Pushing to GitHub...
git push -u origin main

echo.
echo Done! If it asked you to log in to GitHub, your code is now uploaded.
pause
