# EECE430 Assignment 5

This is my Assignment 4 Player List project converted to Docker for Assignment 5.

## Run locally from the project files

Open Docker Desktop first.

Build the image:

```bash
docker build -t player-list-app .
```

Run the container:

```bash
docker run -p 8000:8000 -d --name player-list-container player-list-app
```

Open in browser:

- `http://localhost:8000/`
- `http://localhost:8000/players/`
- `http://localhost:8000/add_player/`

## Run directly from GitHub Container Registry

Pull the image:

```bash
docker pull ghcr.io/chrs-005/eece430-player-list:latest
```

Run it:

```bash
docker run -p 8000:8000 -d --name player-list-ghcr ghcr.io/chrs-005/eece430-player-list:latest
```

## Other available tags

```bash
ghcr.io/chrs-005/eece430-player-list:main
ghcr.io/chrs-005/eece430-player-list:sha-82aaaa7
```

## Note

If the package is private, the collaborator may need to login first:

```bash
docker login ghcr.io
```

Then use their GitHub username and a token with `read:packages`.
