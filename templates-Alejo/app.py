#python
#import os
#from flask import Flask, render_template, request
#from supabase import create_client, Client
#from detenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

app = Flask(__name__)

# Recuperacion de credenciales del entorno 
url: str = os.getenv("SUPABASE_URL")
key: str = os.getenv("SUPABASE_KEY")

# Inicializacion del cliente de Supabase 
supabase: Client = create_client(url, key)

@app.route('/', methods=[ 'GET'])
def inicio():
    # Renderiza la pagina principal con el formulario 
    return render_template('index.html')

app.route('/guardar', methods=['POST'])
def guardar():
    try:
        # 1. Obtencion de datos del formulario HTML
        nombre_completo =
request.form.get('nombre_completo')
        correo_electronico =
request.form.get('correo_electronico')
        edad_texto = request.form.get('edad')
        motivo_visitra = requet.form.get('motivo_visita')
        acepta_reglemnto_valor =
request.form.get('acepta_reglamento')
