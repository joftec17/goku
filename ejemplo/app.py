from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector

app = Flask(__name__)
app.secret_key = 'your_secret_key'

db_config = {
    'host': 'localhost',
    'user': 'songoku2',
    'password': '123456789',
    'database': 'formulario'
}
#-------------------------------------------------------------------
def insertar_usuario(nombre, email, contrasena):
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO usuarios (nombre, email, contrasena) VALUES (%s, %s, %s)',
            (nombre, email, contrasena)
        )
        conn.commit()
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        flash('Error al insertar el usuario.')
    finally:
        conn.close()

def obtener_usuarios():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute('SELECT id, nombre, email FROM usuarios')
        usuarios = cursor.fetchall()
        return usuarios
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        flash('Error al obtener los usuarios.')
        return []
    finally:
        conn.close()




@app.route('/')
def formulario():
    return render_template('formulario.html')

@app.route('/procesar_formulario', methods=['POST'])
def procesar_formulario():
    nombre = request.form['nombre']
    email = request.form['email']
    contrasena = request.form['contrasena']
    if not nombre or not email or not contrasena:
        flash('Todos los campos son obligatorios.')
        return redirect(url_for('formulario'))
    insertar_usuario(nombre, email, contrasena)
    return redirect(url_for('exito'))

@app.route('/exito')
def exito():
    return render_template('exito.html')


@app.route('/usuarios')
def mostrar_usuarios():
    usuarios = obtener_usuarios()
    return render_template('usuarios.html', usuarios=usuarios)



if __name__ == '__main__':
    app.run(debug=True)