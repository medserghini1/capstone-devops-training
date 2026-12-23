# TP6 : configuration, sondes, HPA et Helm

## Reproduire (cluster kind "devops")
    docker build --provenance=false -t capstone-api:0.4 .
    kind load docker-image capstone-api:0.4 --name devops
    kubectl apply -f k8s/config.yaml -f k8s/deployment.yaml -f k8s/service.yaml
    kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
    # kind uniquement : ajouter --kubelet-insecure-tls aux args de metrics-server
    kubectl apply -f k8s/hpa.yaml
    helm lint capstone-chart
    helm install api ./capstone-chart --dry-run=client
    helm install api ./capstone-chart

## Résultats
- Configuration : APP_ENV lu par l'API sur /config (le Secret ne contient qu'une valeur factice)
- Sondes, requests et limits ajoutés au Deployment
- Readiness cassée (/broken) puis corrigée avec kubectl rollout undo
- HPA : 2 -> 4 -> 6 replicas, CPU jusqu'à 213 % (cible 50 %)
- Helm : lint OK, 0 chart en échec

## Exercice IA
Modifications de values.yaml proposées par l'IA, validées par helm lint et dry-run.

## Capture
![kubectl get hpa](get-hpa.png)
