from flask import Flask, render_template, request, redirect
import pandas as pd
import os

app = Flask(__name__)

ARCHIVO = "inventario.xlsx"

# Crear archivo si no existe
if not os.path.exists(ARCHIVO):
    df = pd.DataFrame(columns=["Producto", "Cantidad"])
    df.to_excel(ARCHIVO, index=False)

@app.route('/')
def index():
    df = pd.read_excel(ARCHIVO)
    productos = df.to_dict(orient='records')
    return render_template('index.html', productos=productos)

@app.route('/agregar', methods=['POST'])
def agregar():
    producto = request.form['producto']
    cantidad = int(request.form['cantidad'])

    df = pd.read_excel(ARCHIVO)

    if producto in df["Producto"].values:
        df.loc[df["Producto"] == producto, "Cantidad"] += cantidad
    else:
        nuevo = pd.DataFrame([[producto, cantidad]], columns=["Producto", "Cantidad"])
        df = pd.concat([df, nuevo], ignore_index=True)

    df.to_excel(ARCHIVO, index=False)
    return redirect('/')

@app.route('/buscar', methods=['POST'])
def buscar():
    termino = request.form['buscar']
    df = pd.read_excel(ARCHIVO)
    resultados = df[df["Producto"].str.contains(termino, case=False, na=False)]
    return render_template('index.html', productos=resultados.to_dict(orient='records'))

if __name__ == '__main__':
    app.run(debug=True)