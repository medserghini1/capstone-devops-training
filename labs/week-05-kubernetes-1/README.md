# TP5 : premier déploiement sur kind

## Reproduire
    kind create cluster --name devops
    docker build --provenance=false -t capstone-api:0.1 .
    kind load docker-image capstone-api:0.1 --name devops
    kubectl apply -f k8s/deployment.yaml -f k8s/service.yaml
    kubectl rollout status deploy/capstone-api
    kubectl port-forward svc/capstone-api 8080:80
    curl.exe -i http://127.0.0.1:8080/health   # second terminal

## Diagnostic ImagePullBackOff
1. Symptôme : le nouveau Pod reste en ErrImagePull puis ImagePullBackOff.
2. Diagnostic : kubectl get pods, describe pod et get events.
3. Cause : l’image capstone-api:9.9 n’existe ni sur le nœud kind ni sur Docker Hub.
4. Impact : aucune interruption observée, les 2 anciens Pods restent Running (rolling update).
5. Correction : kubectl rollout undo deploy/capstone-api, puis vérification du rollout.

## Exercices
- Accès à l’API via port-forward : 200 OK
- Passage à 4 replicas : 4/4 Ready
- Suppression d’un Pod : le ReplicaSet le recrée
- Mise à jour du tag : 0.1 vers 0.2 (même image retaguée)

## Exercice IA
Le Deployment maintient des Pods app=capstone-api ; le Service les sélectionne et redirige le port 80 vers 8000.
Erreur injectée : label du template différent du selector. Détectée avec --dry-run=server.

## Capture
![kubectl get pods](get-pods.png)
