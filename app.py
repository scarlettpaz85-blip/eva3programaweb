from flask import Flask, render_template, request

# Inicializa la aplicación Flask
app = Flask(__name__)


# ====================================================================
# RUTA PRINCIPAL (Menú)
# Renderiza el archivo index.html para mostrar los dos botones.
# ====================================================================

@app.route('/')
def index():
    return render_template('index.html')


# ====================================================================
# EJERCICIO 1: Promedio y Aprobación
# Implementa el formulario de notas y el cálculo.
# ====================================================================

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    promedio = None
    estado = None

    if request.method == 'POST':
        try:
            # 1. Obtener y convertir los datos del formulario
            nota1 = float(request.form['nota1'])
            nota2 = float(request.form['nota2'])
            nota3 = float(request.form['nota3'])
            asistencia = float(request.form['asistencia'])

            # 2. Calcular el promedio
            promedio = (nota1 + nota2 + nota3) / 3

            # 3. Determinar el estado (Aprobado/Reprobado)
            # Debe cumplir dos condiciones: promedio >= 40 Y asistencia >= 75% [cite: 34, 35]
            if promedio >= 40 and asistencia >= 75:
                estado = "APROBADO"
            else:
                estado = "REPROBADO"

        except ValueError:
            # Manejo de error si el usuario no ingresa números válidos
            estado = "Error: Asegúrate de ingresar números válidos."
            promedio = 0.0

    # 4. Renderiza la plantilla, pasando los resultados
    return render_template('ejercicio1.html', promedio=promedio, estado=estado)


# ====================================================================
# EJERCICIO 2: Nombre más largo
# Implementa el formulario de nombres y la comparación de caracteres.
# ====================================================================

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    nombre_mas_largo = None
    cantidad_caracteres = None

    if request.method == 'POST':
        # 1. Obtener los 3 nombres
        nombre1 = request.form['nombre1']
        nombre2 = request.form['nombre2']
        nombre3 = request.form['nombre3']

        # Almacenar nombres y sus longitudes
        nombres = {
            nombre1: len(nombre1),
            nombre2: len(nombre2),
            nombre3: len(nombre3)
        }

        # 2. Encontrar el nombre con la longitud máxima
        # 'key=nombres.get' le dice a max que compare los VALORES (longitudes)
        nombre_mas_largo = max(nombres, key=nombres.get)
        cantidad_caracteres = nombres[nombre_mas_largo]  # Obtener la longitud del nombre encontrado

    # 3. Renderiza la plantilla, pasando los resultados
    return render_template('ejercicio2.html',
                           nombre_mas_largo=nombre_mas_largo,
                           cantidad_caracteres=cantidad_caracteres)


if __name__ == '__main__':
    # Inicia la aplicación en modo debug
    app.run(debug=True)