# ejemplo basico de uso de flask
from flask import Flask
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import jsonify

import re
import os

import model.repositorio_grandes_premios as repositorio

app = Flask(__name__)
# en java seria algo como:
# Flask app = new Flask(rutaArchivoActual);




# ----- API REST ------

@app.route("/rest/obtener-grandes-premios")
def obtener_grenades_premios_rest():
    grandesPremios = repositorio.obtener_grandes_premios_json()
    return jsonify(grandesPremios)


@app.route("/rest/obtener-detalles-gran-premio")
def obtener_detalles_gran_premio():
    id = request.args.get("id")
    gran_premio = repositorio.obtener_gran_premio_por_id(id)
    return jsonify(gran_premio)


#app.route si no le digo nada mas solo funciona para peticiones tipo get
# @app.post es para procesar la peticion en post
@app.post("/rest/registrar-reserva-gran-premio")
def registrar_reserva_gran_premio():
     data = request.get_json()

     # seria impoprtante validar como abajo

     repositorio.registrar_reserva_gran_premio(data)
     #return jsonify("recibido: id_gran_premio: " + str(data.get("id_gran_premio")) + \
                    #"nombre: " data.get("reserva").get("nombre"))
     return jsonify("ok")









# RUTA A LA PARTE PÙBLICA, LA APP DE ANGULAR

@app.route("/")
def inicio():
    return render_template("index.html")










# ----- ADMINISTRACION --------


# vamos a proteger la parte de administracion

ADMIN_PASS = "1234"
# para poder usar sessiones en flask necesitamos una clave secreta
app.secret_key = "clave_secreta_1234"

from functools import wraps
from flask import session


def validar_admin(f):
    @wraps(f)
    def funcion_decoradora(*args, **kwargs):
        if session.get("admin") != "ok":
            return redirect(url_for("login_admin"))

        return f(*args, **kwargs)
    return funcion_decoradora


@app.route("/login-admin", methods=["GET", "POST"])
def login_admin():
    if request.method == "POST":
        pass_introducido = request.form.get("pass", "")

        if pass_introducido == ADMIN_PASS:
            session["admin"] = "ok"
            return redirect(url_for("inicio_admin"))

        return render_template("login_admin.html", error="Contraseña incorrecta")

    return render_template("login_admin.html")


@app.route("/logout-admin")
def logout_admin():
    session.pop("admin", None)
    return redirect(url_for("login_admin"))



# al igual que en java definiamos rutas que atender
# con @RequestMapping
@app.route("/admin")
@validar_admin # todas las funciones que tengan esto pueden ser interceptadas por validar_admin
def inicio_admin():
    return render_template("admin.html")


@app.route("/listar-grandes-premios")
def listar_grandes_premios():
    # pedir los grandes premios a la base de datos
    # devolver una vista (html) donde listarlos
    grandes_premios =repositorio.obtener_grandes_premios()
    return render_template("grandes_premios.html", data=grandes_premios)




@app.route("/registrar-gran-premio")
def registrar_gran_premio():
    return render_template("registrar_gran_premio.html")



@app.route("/guardar-nuevo-gran-premio", methods = ["POST"])
def guardar_nuevo_gran_premio():
    # recibir datos del form y registrarlos en bd
    nombre = request.form.get("nombre", "")
    fecha = request.form.get("fecha", "")
    circuito = request.form.get("circuito", "")
    pais = request.form.get("pais", "")
    estado = request.form.get("estado", "")
    fecha = request.form.get("fecha", "")
    vueltas = request.form.get("vueltas", "")
    longitud_km = request.form.get("longitud_km", "")
    ganador = request.form.get("ganador", "")
    vuelta_rapida = request.form.get("vuelta_rapida", "")
    precio_entrada = request.form.get("precio_entrada", "")

    #validaciones de los datos recibidos
    if not re.match(r'^[a-zA-Z0-9\sáéíóúÁÉÍÓÚñÑÜü\-]{2,60}$', nombre):
        return render_template("registrar_gran_premio.html", error = "Nombre debe tener entre 2 y 60 caracteres")

    if not re.match(r'^[a-zA-Z0-9\sáéíóúÁÉÍÓÚñÑÜü\-]{2,60}$', circuito):
            return render_template("registrar_gran_premio.html", error = "Circuito debe tener entre 2 y 60 caracteres")

    if not re.match(r'^[a-zA-Z0-9\sáéíóúÁÉÍÓÚñÑÜü\-]{2,60}$', pais):
            return render_template("registrar_gran_premio.html", error = "Pais debe tener entre 2 y 60 caracteres")

    if not re.match(r'^[a-zA-Z0-9\sáéíóúÁÉÍÓÚñÑÜü\-]{2,60}$', estado):
            return render_template("registrar_gran_premio.html", error = "Estado debe tener entre 2 y 60 caracteres")


    id_generada = repositorio.registrar_gran_premio(nombre, circuito, pais, fecha, vueltas, longitud_km, estado, ganador, vuelta_rapida, precio_entrada)
    
    ruta_actual = os.path.dirname(__file__)
    ruta_portada = os.path.join( ruta_actual, "static", "imagenes", str(id_generada) + ".jpg" )
    ruta_foto2 = os.path.join( ruta_actual, "static", "imagenes", str(id_generada) + "(2).jpg" )
    ruta_foto3 = os.path.join( ruta_actual, "static", "imagenes", str(id_generada) + "(3).jpg" )
    ruta_foto4 = os.path.join( ruta_actual, "static", "imagenes", str(id_generada) + "(4).jpg" )
    ruta_foto5 = os.path.join( ruta_actual, "static", "imagenes", str(id_generada) + "(5).jpg" )


    portada = request.files.get("portada") # name del imput file
    foto2 = request.files.get("foto2") # name del imput file
    foto3 = request.files.get("foto3") # name del imput file
    foto4 = request.files.get("foto4") # name del imput file
    foto5 = request.files.get("foto5") # name del imput file


    if not portada:
          return render_template("registrar_gran_premio.html", error="Debes subir una portada")
    portada.save(ruta_portada)
    foto2.save(ruta_foto2)
    foto3.save(ruta_foto3)
    foto4.save(ruta_foto4)
    foto5.save(ruta_foto5)

    return redirect( url_for("listar_grandes_premios") )



@app.route("/listar-usuarios")
def listar_usuarios():

    usuarios =repositorio.obtener_usuarios()
    return render_template("gestionar_usuarios.html", data=usuarios)


@app.route("/registrar-usuario")
def registrar_usuario():
    return render_template("registrar_usuario.html")


@app.route("/guardar-nuevo-usuario", methods = ["POST"])
def guardar_nuevo_usuario():
    # recibir datos del form y registrarlos en bd
    nombre = request.form.get("nombre", "")
    edad = request.form.get("edad", "")
    email = request.form.get("email", "")
    telefono = request.form.get("telefono", "")
    circuito_favorito = request.form.get("circuito_favorito", "")
    piloto_favorito = request.form.get("piloto_favorito", "")

    #validaciones de los datos recibidos
    if not re.match(r'^[a-zA-Z0-9\sáéíóúÁÉÍÓÚñÑÜü\-]{2,60}$', nombre):
        return render_template("registrar_gran_premio.html", error = "Nombre debe tener entre 2 y 60 caracteres")

    if not re.match(r'^[a-zA-Z0-9\sáéíóúÁÉÍÓÚñÑÜü\-]{2,60}$', circuito_favorito):
            return render_template("registrar_gran_premio.html", error = "Circuito favorito debe tener entre 2 y 60 caracteres")
   
    if not re.match(r'^[a-zA-Z0-9\sáéíóúÁÉÍÓÚñÑÜü\-]{2,60}$', piloto_favorito):
            return render_template("registrar_gran_premio.html", error = "Piloto favorito debe tener entre 2 y 60 caracteres")

    repositorio.registrar_usuario(nombre, edad, email, telefono, circuito_favorito, piloto_favorito)
    return redirect( url_for("listar_usuarios") )




# ----- OPERACIONES ADMIN PARA RESERVAS

@app.route("/listar-reservas")
def listar_reservas():
     return render_template("reservas.html", reservas= repositorio.obtener_reservas())




@app.route("/borrar-gran-premio/<int:id>")
def borrar_gran_premio(id):
    repositorio.borrar_gran_premio(id)
    return redirect( url_for("listar_grandes_premios") )



@app.route("/editar-gran-premio/<int:id>")
def editar_gran_premio(id):
    gran_premio = repositorio.obtener_gran_premio_por_id(id)
    return render_template("editar_gran_premio.html", gran_premio=gran_premio)




@app.route("/actualizar-gran-premio", methods=["POST"])
def actualizar_gran_premio():
    id = request.form.get("id", "")
    nombre = request.form.get("nombre", "")
    circuito = request.form.get("circuito", "")
    pais = request.form.get("pais", "")
    fecha = request.form.get("fecha", "")
    estado = request.form.get("estado", "")
    vueltas = request.form.get("vueltas", "")
    longitud_km = request.form.get("longitud_km", "")
    ganador = request.form.get("ganador", "")
    vuelta_rapida = request.form.get("vuelta_rapida", "")
    precio_entrada = request.form.get("precio_entrada", "")

    if not re.match(r'^[a-zA-Z0-9\sáéíóúÁÉÍÓÚñÑÜü\-]{2,60}$', nombre):
        gran_premio = repositorio.obtener_gran_premio_por_id(id)
        return render_template("editar_gran_premio.html", gran_premio=gran_premio, error="Nombre debe tener entre 2 y 60 caracteres")

    if not re.match(r'^[a-zA-Z0-9\sáéíóúÁÉÍÓÚñÑÜü\-]{2,60}$', circuito):
        gran_premio = repositorio.obtener_gran_premio_por_id(id)
        return render_template("editar_gran_premio.html", gran_premio=gran_premio, error="Circuito debe tener entre 2 y 60 caracteres")

    if not re.match(r'^[a-zA-Z0-9\sáéíóúÁÉÍÓÚñÑÜü\-]{2,60}$', pais):
        gran_premio = repositorio.obtener_gran_premio_por_id(id)
        return render_template("editar_gran_premio.html", gran_premio=gran_premio, error="Pais debe tener entre 2 y 60 caracteres")

    if not re.match(r'^[a-zA-Z0-9\sáéíóúÁÉÍÓÚñÑÜü\-]{2,60}$', estado):
        gran_premio = repositorio.obtener_gran_premio_por_id(id)
        return render_template("editar_gran_premio.html", gran_premio=gran_premio, error="Estado debe tener entre 2 y 60 caracteres")

    repositorio.actualizar_gran_premio(id, nombre, circuito, pais, fecha, vueltas, longitud_km, estado, ganador, vuelta_rapida, precio_entrada)

    ruta_actual = os.path.dirname(__file__)
    ruta_portada = os.path.join(ruta_actual, "static", "imagenes", str(id) + ".jpg")
    ruta_foto2 = os.path.join(ruta_actual, "static", "imagenes", str(id) + "(2).jpg")
    ruta_foto3 = os.path.join(ruta_actual, "static", "imagenes", str(id) + "(3).jpg")
    ruta_foto4 = os.path.join(ruta_actual, "static", "imagenes", str(id) + "(4).jpg")
    ruta_foto5 = os.path.join(ruta_actual, "static", "imagenes", str(id) + "(5).jpg")

    portada = request.files.get("portada")
    foto2 = request.files.get("foto2")
    foto3 = request.files.get("foto3")
    foto4 = request.files.get("foto4")
    foto5 = request.files.get("foto5")

    if portada and portada.filename:
        portada.save(ruta_portada)
    if foto2 and foto2.filename:
        foto2.save(ruta_foto2)
    if foto3 and foto3.filename:
        foto3.save(ruta_foto3)
    if foto4 and foto4.filename:
        foto4.save(ruta_foto4)
    if foto5 and foto5.filename:
        foto5.save(ruta_foto5)

    return redirect(url_for("listar_grandes_premios"))




@app.route("/borrar-reserva/<int:id>")
def borrar_reserva(id):
    repositorio.borrar_reserva(id)
    return redirect(url_for("listar_reservas"))





@app.route("/editar-reserva/<int:id>")
def editar_reserva(id):
    reserva = repositorio.obtener_reserva_por_id(id)
    grandes_premios = repositorio.obtener_grandes_premios()
    return render_template("editar_reserva.html", reserva=reserva, grandes_premios=grandes_premios)


@app.route("/actualizar-reserva", methods=["POST"])
def actualizar_reserva():
    id = request.form.get("id", "")
    nombre = request.form.get("nombre", "")
    apellidos = request.form.get("apellidos", "")
    email = request.form.get("email", "")
    telefono = request.form.get("telefono", "")
    numero_tarjeta = request.form.get("numero_tarjeta", "")
    pass_reserva = request.form.get("pass", "")
    cant_personas = request.form.get("cant_personas", "")
    id_gran_premio = request.form.get("id_gran_premio", "")

    repositorio.actualizar_reserva(
        id, nombre, apellidos, email, telefono,
        numero_tarjeta, pass_reserva, cant_personas, id_gran_premio
    )
    return redirect(url_for("listar_reservas"))



#estas dos lineas no haran falta en el hosting
app.config['DEBUG'] = True
app.run()