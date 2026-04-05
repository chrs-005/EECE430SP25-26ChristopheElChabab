# EECE430 Assignment 5 - Player List Docker

This repository contains the Assignment 4 Player List Django project adapted for Assignment 5 using Docker.

## Part 1: Build the Docker image

Open Docker Desktop first.

Navigate to the project folder:

```bash
cd Christophe-ElChabab-mysite1
```

Build the image:

```bash
docker build -t player-list-app .
```

## Part 2: Run the Docker container

Run the image:

```bash
docker run -p 8000:8000 -d --name player-list-container player-list-app
```

Open the application in the browser:

- Main page: `http://localhost:8000/`
- Player list: `http://localhost:8000/players/`
- Add player: `http://localhost:8000/add_player/`
- Django admin: `http://localhost:8000/admin/`

## Part 3: Upload to GitHub

Initialize git inside the project folder if needed:

```bash
git init
git add .
git commit -m "Assignment 5: Dockerize Player List project"
git branch -M main
git remote add origin https://github.com/chrs-005/EECE430SP25-26ChristopheElChabab.git
git push -u origin main
```

## Part 4: Run from GitHub

Clone the repository:

```bash
git clone https://github.com/chrs-005/EECE430SP25-26ChristopheElChabab.git
cd EECE430SP25-26ChristopheElChabab
```

Build and run again:

```bash
docker build -t player-list-app .
docker run -p 8000:8000 -d --name player-list-container player-list-app
```

## Files added for Docker

- `Dockerfile`
- `requirements.txt`
- `.dockerignore`

## Important note

The Dockerfile follows the tutorial structure closely. The base image uses `python:3.13-slim` instead of `python:3.11-slim` because this project uses `Django 6.0.3`, which requires a newer Python version.
