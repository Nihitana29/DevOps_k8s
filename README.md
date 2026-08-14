# 🚀 Projet DevOps K8s : Déploiement Portfolio GitOps (K3s, Nginx 4 Replicas, Ingress SSL & ArgoCD)

Ce projet met en œuvre une architecture **GitOps** complète pour déployer un portfolio web sur un cluster **K3s** avec **4 répliques Nginx**, sécurisé en **HTTPS (SSL/TLS)** via un **Ingress**, et synchronisé automatiquement grâce à **ArgoCD**.

---

## 🏗️ Architecture du Projet

```
DevOps_k8s/
├── Dockerfile                  # Fichier de conteneurisation Nginx
├── porfolio/                   # Fichiers statiques du portfolio (index.html, cv, photos...)
├── k8s/                        # Manifestes Kubernetes & ArgoCD
│   ├── deployment.yaml         # Deployment Nginx (replicas: 4)
│   ├── service.yaml            # Service ClusterIP (Port 80)
│   ├── ingress.yaml            # Ingress Traefik avec TLS/SSL (portfolio.local)
│   └── argocd-app.yaml         # Application ArgoCD (GitOps)
└── README.md
```

---

## 🛠️ Étapes de Déploiement

> 🔑 **Important (Permissions `kubectl` sous K3s)** :
> Exécutez cette commande une fois dans votre terminal pour que `kubectl` fonctionne sans `sudo` ni erreur de permission :
> ```bash
> export KUBECONFIG=$HOME/.kube/config
> ```
> *(Ou ajoutez `export KUBECONFIG=$HOME/.kube/config` dans votre file `~/.bashrc`).*

---

### 1️⃣ Construire & Charger l'image Docker

Construire l'image Nginx du portfolio :
```bash
docker build -t portfolio-nginx:v1 .
```

Si vous souhaitez importer l'image directement dans votre K3s local (containerd) :
```bash
docker save portfolio-nginx:v1 -o portfolio-nginx.tar
sudo k3s ctr images import portfolio-nginx.tar
```
*(Ou poussez votre image sur Docker Hub / GitHub Container Registry : `docker push votre-compte/portfolio-nginx:v1`)*

---

### 2️⃣ Générer le certificat SSL/TLS Kubernetes

Un secret nommé `portfolio-tls-secret` contenant votre certificat SSL auto-signé a **déjà été créé et activé** dans votre cluster K3s.

Si vous souhaitez le régénérer manuellement ou le réappliquer :
```bash
# 1. Génération de la clé privée et du certificat TLS (pour portfolio.local)
openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout tls.key -out tls.crt \
  -subj "/CN=portfolio.local/O=Portfolio"

# 2. Création/Mise à jour idempotente du Secret Kubernetes TLS
kubectl create secret tls portfolio-tls-secret \
  --cert=tls.crt --key=tls.key \
  --dry-run=client -o yaml | kubectl apply -f -
```

> 💡 **Note Production (cert-manager)** : Si votre sujet demande l'automatisation SSL avec **cert-manager** (ex: Let's Encrypt), vous pouvez ajouter l'annotation `cert-manager.io/cluster-issuer: "letsencrypt-prod"` dans [`k8s/ingress.yaml`](file:///home/diirrots/Documents/DevOps_k8s/k8s/ingress.yaml) à la place du secret manuel.

---

### 3️⃣ Tester l'application localement sur Kubernetes

Vous pouvez appliquer manuellement les manifestes Kubernetes pour vérifier que les **4 répliques Nginx** démarrent correctement :

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/ingress.yaml
```

Pour vérifier les 4 répliques :
```bash
kubectl get pods -l app=nginx-portfolio
```
*Résultat attendu : 4 Pods en état `Running`.*

---

### 4️⃣ Configurer la résolution DNS locale (`/etc/hosts`)

Pour tester l'accès HTTPS via le domaine `portfolio.local`, ajoutez cette ligne dans `/etc/hosts` :
```bash
127.0.0.1 portfolio.local
```

Puis testez avec cURL ou votre navigateur :
```bash
curl -k https://portfolio.local
```

---

### 5️⃣ Connexion avec ArgoCD (GitOps)

1. Initialisez le dépôt Git et poussez-le sur GitHub :
   ```bash
   git init
   git add .
   git commit -m "Initial commit - Portfolio k8s & ArgoCD"
   git remote add origin https://github.com/votre-nom-utilisateur/DevOps_k8s.git
   git branch -M main
   git push -u origin main
   ```

2. Modifiez l'URL dans `k8s/argocd-app.yaml` pour mettre votre dépôt GitHub.

3. Déployez l'application dans ArgoCD :
   ```bash
   kubectl apply -f k8s/argocd-app.yaml
   ```

ArgoCD surveillera automatiquement votre dépôt GitHub et appliquera immédiatement toute modification poussée sur la branche `main` ! 🚀
