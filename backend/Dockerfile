FROM python:3.11-slim

WORKDIR /app

# Copier uniquement les fichiers nécessaires pour installer les dépendances
COPY requirements.txt .
RUN pip install torch==2.1.0+cpu torchvision==0.16.0+cpu torchaudio==2.1.0+cpu \
    --index-url https://download.pytorch.org/whl/cpu
RUN pip install -r requirements.txt
RUN pip install "numpy<2.0" elasticsearch==8.17.0

# Copier le reste du code seulement après
COPY . .

EXPOSE 5000
CMD ["python", "backend.py"]
