# 🧠 svm-bow-api

API REST para análisis de sentimiento utilizando un modelo **Support Vector Machine (SVM)** entrenado con vectorización **Bag of Words (BoW)**.  
Desarrollada en **Python + Flask**, y completamente contenedorizada con **Docker**, esta API permite clasificar texto en tres categorías:  
➡️ **Positivo**, **Negativo** o **Neutral**.

---

## 📋 Características

- Modelo SVM lineal optimizado con datos reales (Google Play Reviews).  
- Vectorización basada en Bag of Words.  
- Clasificación multiclase: `0 = Positive`, `1 = Negative`, `2 = Neutral`.  
- API liviana, lista para producción con Docker.  
- Ideal para despliegues en **AWS EC2**, **ECS**, **Azure**, o **Google Cloud Run**.

---

## 🐍 Tecnologías

- **Python 3.9+**  
- **Flask** (framework web)  
- **scikit-learn** (entrenamiento del modelo)  
- **joblib** (serialización del modelo y vectorizador)  
- **Docker** (empaquetado y despliegue)

---

## ⚙️ Instalación local

1️⃣ Clonar el repositorio o descargar los archivos:
```bash
git clone https://github.com/AntonioVidalReyes/svm-bow-api.git
cd svm-bow-api
```

2️⃣ Crear entorno virtual e instalar dependencias:
```bash
pip install -r requirements.txt
```

3️⃣ Ejecutar la API:
```bash
python app.py
```

La API se ejecutará en:  
📍 [http://localhost:5000](http://localhost:5000)

---

## 🐳 Ejecución con Docker

### 🔹 Construir la imagen
```bash
docker build -t svm-bow-api .
```

### 🔹 Ejecutar el contenedor
```bash
docker run -d -p 5000:5000 svm-bow-api
```

Accede en tu navegador a:
```
http://localhost:5000/
```

---

## 📡 Uso del endpoint `/predict`

### 🔹 Petición (ejemplo con `curl`)
```bash
curl -X POST http://localhost:5000/predict \
     -H "Content-Type: application/json" \
     -d '{"text": "I love this app"}'
```

### 🔹 Respuesta JSON
```json
{
  "texto": "I love this app",
  "prediccion_num": 0,
  "sentimiento": "Positive"
}
```

---

## 🚀 Despliegue en AWS EC2

1. Crear instancia EC2 (Ubuntu 22.04).  
2. Instalar Docker:
   ```bash
   sudo apt update
   sudo apt install -y docker.io
   sudo usermod -aG docker ubuntu
   newgrp docker
   ```
3. Instalar contenedor desde Docker Hub
   ```bash
   docker pull svm-bow-api
   docker run -d -p 80:5000 --name svm-bow-api antlankis/svm-bow-api
   ```
   Otro metodo
4. Subir archivos con `scp` o clonar el repositorio desde Github:
   ```bash
   scp -i "tu_llave.pem" -r svm-bow-api ubuntu@<IP_PUBLICA>:/home/ubuntu/
   ```
5. Construir contenedor y ejecutar:
   ```bash
   cd svm-bow-api
   docker build -t svm-bow-api .
   docker run -d -p 80:5000 --name svm-bow-api svm-bow-api
   ```
6. Probar la api desde api tester con metodo post usando la IP publica de la instancia de EC2
   ```
   http://<IP_PUBLICA_DE_EC2>/
   ```
---

## 🧾 Estructura del proyecto

```
svm-bow-api/
│
├── app.py                  # API Flask
├── modelo_SVM_BoW.pkl      # Modelo entrenado
├── vectorizador_BoW.pkl    # Vectorizador Bag of Words
├── requirements.txt        # Dependencias
└── Dockerfile              # Imagen Docker
```

---

## 🧠 Ejemplo de salida del modelo

| Texto                          | Predicción Num | Sentimiento |
|--------------------------------|----------------|--------------|
| "I love this app"              | 0              | Positive     |
| "This update is very bad"      | 1              | Negative     |
| "the app is saw saw"           | 2              | Neutral      |

---

## 🧩 Autor

**Desarrollado por:** *Antonio Vidal*  
📬 Contacto: [GitHub](https://github.com/AntonioVidalReyes)

---

## 🏷️ Licencia

Este proyecto se distribuye bajo la licencia **MIT**, de uso libre para fines académicos y comerciales.
