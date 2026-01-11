# Deploying to Render

## Prerequisites
- [Render account](https://render.com) (free)
- [GitHub account](https://github.com) (free)
- Git installed on your computer

## Step-by-Step Deployment Guide

### 1. Initialize Git Repository

Open terminal in the project directory and run:

```bash
git init
git add .
git commit -m "Initial commit - House Price Prediction App"
```

### 2. Create GitHub Repository

1. Go to [GitHub](https://github.com) and log in
2. Click the "+" icon in the top right and select "New repository"
3. Name it `house-price-prediction`
4. Leave it **public** (required for free Render deployment)
5. **Do NOT** initialize with README, .gitignore, or license
6. Click "Create repository"

### 3. Push to GitHub

Copy the commands from GitHub (they'll look like this):

```bash
git remote add origin https://github.com/YOUR_USERNAME/house-price-prediction.git
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username.

### 4. Deploy on Render

1. Go to [Render Dashboard](https://dashboard.render.com)
2. Click "New +" and select "Web Service"
3. Click "Connect account" to link your GitHub (if not already linked)
4. Find and select your `house-price-prediction` repository
5. Configure the service:
   - **Name**: `house-price-prediction` (or any name you prefer)
   - **Region**: Choose the closest to you
   - **Branch**: `main`
   - **Root Directory**: Leave blank
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app` (should auto-detect from Procfile)
   - **Instance Type**: `Free`

6. Click "Create Web Service"

### 5. Wait for Deployment

Render will:
- Clone your repository
- Install dependencies
- Start your application
- Provide a live URL (e.g., `https://house-price-prediction-xxxx.onrender.com`)

This usually takes 2-3 minutes.

### 6. Access Your App

Once deployment is complete, click on the URL provided by Render to access your live application!

## Important Notes

⚠️ **Free Tier Limitations:**
- Service will spin down after 15 minutes of inactivity
- First request after inactivity will take 30-60 seconds to wake up
- 750 hours/month free usage

## Updating Your Deployment

Whenever you make changes:

```bash
git add .
git commit -m "Description of changes"
git push
```

Render will automatically redeploy your app!

## Troubleshooting

**If deployment fails:**
1. Check the logs in Render dashboard
2. Ensure all files are committed to Git
3. Verify requirements.txt includes all dependencies
4. Make sure Procfile exists and is correct

**Common Issues:**
- **Port binding**: Render automatically sets the PORT environment variable
- **Missing dependencies**: Add them to requirements.txt
- **Build errors**: Check Python version in runtime.txt

## Need Help?

Contact Render support or check their [documentation](https://render.com/docs).
