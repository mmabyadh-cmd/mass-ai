# WHAT TO DO IN GITHUB - 5 mins

## Option A: Website (Easiest)
1. Go to github.com -> + -> New repository
2. Name: mass-ai | Description: MASS - M2A's Autonomous Support System
3. Choose Public, Check Add README, Create repository
4. Click Add file -> Upload files -> Drag ALL files from this folder -> Commit
5. Done!

## Option B: Terminal / VS Code (Pro)
```
cd mass-ai
git init
git add .
git commit -m "MASS V1 - All Features - by M2A"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/mass-ai.git
git push -u origin main
```

## Update anytime
```
git add .
git commit -m "MASS: added new skill"
git push
```

## Run MASS
```
pip install -r requirements.txt
python main.py
```
