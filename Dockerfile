FROM nginx:alpine

# Copie des fichiers statiques du portfolio dans le dossier web par défaut d'Nginx
COPY porfolio/ /usr/share/nginx/html/

# Exposition du port HTTP
EXPOSE 80

# Lancement de Nginx en arrière-plan principal
CMD ["nginx", "-g", "daemon off;"]
