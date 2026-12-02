# Image de déploiement légère basée sur Python 3.12 slim
FROM python:3.12-slim

# Répertoire de travail dans le conteneur
WORKDIR /app

# Installer uniquement Streamlit (sans pytest, inutile en production)
RUN pip install --no-cache-dir "streamlit>=1.40"

# Copier uniquement les fichiers nécessaires à l'exécution de l'application
COPY app.py conversions.py ./

# Exposer le port par défaut de Streamlit
EXPOSE 8501

# Lancer Streamlit en mode headless et accessible depuis l'extérieur du conteneur
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0", "--server.headless=true"]
