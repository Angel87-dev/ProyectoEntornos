import os
from flask import Flask
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')

@app.route('/')
def home():
    return "Aplicación funcionando correctamente 🚀"

@app.route('/saludo/<nombre>')
def saludo(nombre):
    return f"Hola {nombre}, tu aplicación está funcionando correctamente 😎"

if __name__ == '__main__':
    port = int(os.getenv("PORT", 5000))
    app.run(debug=True, port=port)