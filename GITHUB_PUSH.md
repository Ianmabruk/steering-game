# 🔑 GitHub Push Instructions

## Push Command (Run This)

```bash
cd /home/ian-mabruk/steering/ets2-controller
git branch -M main
git push -u origin main
```

## If You Get Authentication Error

Follow these steps:

### Step 1: Create Personal Access Token

1. Go to: https://github.com/settings/tokens/new
2. Login if needed
3. Fill in:
   - **Token name:** ETS2-Controller-Push
   - **Expiration:** 90 days
   - **Select scopes:**
     - ✅ `repo` (Full control of private repositories)
     - ✅ `workflow` (Update GitHub Actions)
4. Click "Generate token"
5. **Copy the token immediately** (looks like `ghp_xxxxxxxxxxxx...`)
6. **Keep it safe** - you won't see it again!

### Step 2: Store Token (macOS/Linux)

```bash
# Store token in git credential manager
git config --global credential.helper store

# Then run push command below
# It will ask for password - paste the token there
git push -u origin main
```

Or use environment variable:

```bash
export GH_TOKEN="your-token-here"
git push -u origin main
```

### Step 3: Run Push Command

```bash
cd /home/ian-mabruk/steering/ets2-controller
git branch -M main
git push -u origin main
```

When prompted:
- **Username:** Your GitHub username (or leave empty)
- **Password:** Paste your personal access token

## ✅ Verify Success

Go to: https://github.com/Ianmabruk/steering-game

You should see all your code there!

## 🎉 You're Done!

Your code is now on GitHub. Share the link with others!
