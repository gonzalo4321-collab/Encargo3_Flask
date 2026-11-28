from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    promedio = None
    estado = None
    if request.method == 'POST':
        n1 = float(request.form['nota1'])
        n2 = float(request.form['nota2'])
        n3 = float(request.form['nota3'])
        asistencia = float(request.form['asistencia'])

        promedio = round((n1 + n2 + n3) / 3, 1)

        if promedio >= 40 and asistencia >= 75:
            estado = "APROBADO"
        else:
            estado = "REPROBADO"

    return render_template('ejercicio1.html', promedio=promedio, estado=estado)


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mayor_nombre = None
    cantidad = None
    if request.method == 'POST':
        nombres = [
            request.form['nombre1'],
            request.form['nombre2'],
            request.form['nombre3']
        ]

        mayor_nombre = max(nombres, key=len)
        cantidad = len(mayor_nombre)

    return render_template('ejercicio2.html', mayor_nombre=mayor_nombre, cantidad=cantidad)


if __name__ == '__main__':
    app.run(debug=True)