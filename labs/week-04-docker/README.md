# TP4 : Dockerfile, Compose et GHCR

## Reproduire
    docker build -t capstone-api:0.1 .
    docker compose up -d --build
    docker compose ps
    curl.exe -i http://127.0.0.1:8000/health
    docker compose down

## Comparaison des tailles

| Image | Disk usage | Content size |
|---|---|---|
| Une seule étape (python:3.12) | 1.71 GB | 444 MB |
| Multi-stage (python:3.12-slim) | 240 MB | 57.3 MB |

Réduction d'environ 86 %, due à la base slim et au multi-stage.

## Durcissement
- Utilisateur non-root (uid 10001)
- HEALTHCHECK sur /health
- .dockerignore (.git, .venv, caches, .env, tests)
- Mots de passe Compose réservés au TP

## Exercice IA
L'IA a relu le Dockerfile et signalé l'absence du second FROM. Correction vérifiée par un build, l'état healthy et la commande id.

## Capture
![docker compose ps](compose-ps.png)

## Publication
Le job build pousse l'image vers GHCR après fusion dans main.
