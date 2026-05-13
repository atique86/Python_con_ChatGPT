from flask import Flask, redirect, render_template, url_for

from cliente import Cliente
from cliente_dao import ClienteDAO
from cliente_forma import ClienteForma

app = Flask(__name__)

app.config['SECRET_KEY'] = 'mi_clave_secreta'

titulo_app = 'Zona Fit (GYM)'

@app.route('/') # url: http://localhost:5000/
@app.route('/inicio') # url: http://localhost:5000/inicio
def inicio():
    app.logger.debug('Entramos al path de inicio /')
    # Recuperar los clientes de la base de datos
    clientes_db = ClienteDAO.seleccionar()
    # Crear un objeto de cliente form vacío
    cliente = Cliente()
    cliente_forma = ClienteForma(obj=cliente)
    return render_template('index.html', titulo=titulo_app, clientes=clientes_db, forma=cliente_forma)

@app.route('/guardar', methods=['POST'])
def guardar():
    # Crear los objetos de cliente inicialmente vacíos
    cliente = Cliente()
    cliente_forma = ClienteForma(obj=cliente)
    if cliente_forma.validate_on_submit():
        # Rellenar el objeto cliente con los datos del formulario
        cliente_forma.populate_obj(cliente)
        if not cliente.id:
        # Insertar el cliente en la base de datos
            ClienteDAO.insertar(cliente)
        else:
            ClienteDAO.actualizar(cliente)
        app.logger.warning('Formulario no válido')
    # Redirigir a la página de inicio para mostrar la lista actualizada de clientes
    return redirect(url_for('inicio'))

@app.route('/limpiar')
def limpiar():
    return redirect(url_for('inicio'))

@app.route('/editar/<int:id>')
def editar(id):
    # Recuperar el cliente de la base de datos por su ID
    cliente_db = ClienteDAO.seleccionar_por_id(id)
    if cliente_db is not None:
        # Crear un formulario de cliente con los datos del cliente recuperado
        cliente_forma = ClienteForma(obj=cliente_db)
        # Recuperar el listado de clientes para mostrarlos al inicio
        clientes_db = ClienteDAO.seleccionar()
        return render_template('index.html', titulo=titulo_app, forma=cliente_forma, clientes=clientes_db)
    else:
        # Si no se encuentra el cliente, redirigir a la página de inicio
        return redirect(url_for('inicio'))
    
@app.route('/eliminar/<int:id>')
def eliminar(id):
    # Recuperar el cliente de la base de datos por su ID
    cliente = Cliente(id=id)
    ClienteDAO.eliminar(cliente)
    # Redirigir a la página de inicio para mostrar la lista actualizada de clientes
    return redirect(url_for('inicio'))

if __name__ == '__main__':
    app.run(debug=True)