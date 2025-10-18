import joblib
import pandas as pd
from flask import Flask, request, jsonify

# ==============================
# 1. Inicializar la aplicación
# ==============================
app = Flask(__name__)

# ==============================
# 2. Cargar el modelo y vectorizador
# ==============================
modelo = joblib.load("modelo_SVM_BoW.pkl")
vectorizer = joblib.load("vectorizador_BoW.pkl")

# ==============================
# 3. Ruta de prueba
# ==============================
@app.route('/')
def home():
    return jsonify({"mensaje": "✅ API de Análisis de Sentimientos funcionando correctamente"})

# ==============================
# 4. Endpoint de predicción
# ==============================
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Recibir JSON desde el cliente
        data = request.get_json()

        if not data or 'texto' not in data:
            return jsonify({"error": "Falta el campo 'texto' en el JSON"}), 400

        texto = data['texto']
        X = vectorizer.transform([texto])
        pred = modelo.predict(X)[0]
        # Clasificación en tres categorías
        if pred == 0:
            sentimiento = "POSITIVO 😊"
        elif pred == 1:
            sentimiento = "NEGATIVO 😡"
        elif pred == 2:
            sentimiento = "NEUTRAL 😐"
        else:
            sentimiento = "DESCONOCIDO ❓"

        # Respuesta en formato JSON
        return jsonify({
            "texto": texto,
            "sentimiento": sentimiento,
            "valor": int(pred)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ==============================
# 5. Ejecutar servidor
# ==============================
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=False)
