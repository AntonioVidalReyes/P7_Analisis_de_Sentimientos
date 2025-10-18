FROM python:3.9-slim

WORKDIR /app

# Copiar archivos necesarios
COPY app.py modelo_SVM_BoW.pkl vectorizador_BoW.pkl requirements.txt ./

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Exponer puerto
EXPOSE 5000

# Comando para ejecutar la app
CMD ["python", "app.py"]
