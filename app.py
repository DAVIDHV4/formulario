import os
import requests # Libreria para enviar datos
from flask import Flask, render_template, request

app = Flask(__name__)

# ==========================================
# PEGA TU LINK DE MAKE AQUI ABAJO (dentro de las comillas):
URL_WEBHOOK = "https://hook.eu1.make.com/ajbldhthu1hxdtkc2lpl3lb1dvyz7569" 
# ==========================================

CARPETA_LOCAL = 'uploads'
os.makedirs(CARPETA_LOCAL, exist_ok=True)

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def subir():
    if 'archivo' not in request.files:
        return 'No hay archivo', 400
    
    file = request.files['archivo']
    
    if file.filename == '':
        return 'Nombre vacío', 400

    if file:
        # 1. Guardar en tu PC primero
        ruta_local = os.path.join(CARPETA_LOCAL, file.filename)
        file.save(ruta_local)

        # 2. Enviar a Make
        try:
            # Preparamos el archivo para enviarlo
            files_payload = {
                'file': (file.filename, open(ruta_local, 'rb'))
            }
            
            # ¡Fuego! Enviamos el archivo a Make
            requests.post(URL_WEBHOOK, files=files_payload)
            
            return f'<h1>¡Enviado!</h1><p>El archivo {file.filename} se envió a Make.</p><a href="/">Volver</a>'

        except Exception as e:
            return f'Error: {str(e)}', 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)