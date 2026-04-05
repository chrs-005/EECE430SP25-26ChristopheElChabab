# EECE430 Assignment 5 - Player List Docker

This repository contains the Assignment 4 Player List Django project adapted for Assignment 5 using Docker.

## Part 1: Build the Docker image locally

Open Docker Desktop first.

Navigate to the project folder:

```bash
cd EECE430SP25-26ChristopheElChabab
```

Build the image:

```bash
docker build -t player-list-app .
```

## Part 2: Run the Docker container locally

Run the image:

```bash
docker run -p 8000:8000 -d --name player-list-container player-list-app
```

Open the application in the browser:

- Main page: `http://localhost:8000/`
- Player list: `http://localhost:8000/players/`
- Add player: `http://localhost:8000/add_player/`
- Django admin: `http://localhost:8000/admin/`

## Part 3: Run directly from GitHub Container Registry

This repository now publishes a Docker image to GitHub Container Registry using GitHub Actions.

Published image name:

```bash
ghcr.io/chrs-005/eece430-player-list
```

Useful tags:

```bash
latest
main
sha-<commit-sha>
```

Pull and run the latest image:

```bash
docker pull ghcr.io/chrs-005/eece430-player-list:latest
docker run -p 8000:8000 -d --name player-list-ghcr ghcr.io/chrs-005/eece430-player-list:latest
```

You can also pull a specific pushed version:

```bash
docker pull ghcr.io/chrs-005/eece430-player-list:main
docker pull ghcr.io/chrs-005/eece430-player-list:sha-<commit-sha>
```

## Part 4: GitHub Actions workflow

The workflow file is located at:

- `.github/workflows/docker-publish.yml`

It automatically builds and pushes the Docker image to GHCR when code is pushed to `main`.

## Important access note

- If the repository and package are public, anyone can pull the image directly.
- If the repository or package is private, collaborators may need to sign in first:

```bash
docker login ghcr.io
```

Use your GitHub username and a Personal Access Token with `read:packages` permission.

## Files added for Docker

- `Dockerfile`
- `requirements.txt`
- `.dockerignore`
- `.github/workflows/docker-publish.yml`

## Important note

The Dockerfile follows the tutorial structure closely. The base image uses `python:3.13-slim` instead of `python:3.11-slim` because this project uses `Django 6.0.3`, which requires a newer Python version.
