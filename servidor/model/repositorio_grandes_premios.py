from . import conexion


# operaciones para
# crear, listar y borrar conciertos en base de datos


def obtener_reservas():
    con = conexion.conectar()
    sql = """
    SELECT
        r.id,
        r.nombre,
        r.apellidos,
        r.email,
        r.telefono,
        r.numero_tarjeta,
        r.pass,
        r.cant_personas,
        r.id_gran_premio,
        g.nombre AS nombre_gran_premio,
        COALESCE(strftime('%d/%m/%Y', g.fecha), g.fecha) AS fecha_gran_premio
    FROM reservas AS r
    LEFT JOIN grandes_premios AS g
        ON CAST(r.id_gran_premio AS INTEGER) = g.id
    ORDER BY r.id DESC
    """
    con.row_factory = dict_factory
    cur = con.cursor()
    cur.execute(sql)
    resultado = cur.fetchall()
    cur.close()
    con.close()
    return resultado








def obtener_grandes_premios():
    # conectar con la base de datos y obtener los grandes premios
    con = conexion.conectar()

    # usar conexion para sacar los conciertos
    sql_select = "SELECT * FROM grandes_premios order by id desc"
    con.row_factory = conexion.sqlite3.Row  # para que devuelva diccionarios en vez de tuplas
    cur = con.cursor()  # cursor es un objeto que permite ejecutar consultas y obtener resultados
    # en python hay diccionarios, es un array donde cada elemento tiene una palabra asociada
    # numeros = [4, 5, 6] => numeros[0] = 4
    # diccionario = {"uno" : 2, "otro" : 4 }

    cur.execute(sql_select)
    resultado = cur.fetchall()  # devuelve todos los resultados de la consulta
    cur.close()
    con.close()
    return resultado




def registrar_gran_premio(nombre, circuito, pais, fecha, vueltas, longitud, estado, ganador, vuelta_rapida, precio_entrada):
    con = conexion.conectar()
    sql = "INSERT INTO grandes_premios(nombre, circuito, pais, fecha, vueltas, longitud, estado, ganador, vuelta_rapida, precio_entrada)" \
    "values(?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"

    cur = con.cursor()
    cur.execute(sql, (nombre, circuito, pais, fecha, vueltas, longitud, estado, ganador, vuelta_rapida, precio_entrada))
    con.commit()
    cur.close()
    con.close()
    return cur.lastrowid # devuelve la id generada


def obtener_usuarios():
    con = conexion.conectar()
    sql = "SELECT * FROM usuarios order by id desc"
    con.row_factory = conexion.sqlite3.Row
    cur = con.cursor()  # cursor es un objeto que permite ejecutar consultas y obtener resultados
        # en python hay diccionarios, es un array donde cada elemento tiene una palabra asociada
        # numeros = [4, 5, 6] => numeros[0] = 4
        # diccionario = {"uno" : 2, "otro" : 4 }
    
    cur.execute(sql)
    resultado = cur.fetchall()  # devuelve todos los resultados de la consulta
    cur.close()
    con.close()
    return resultado



def registrar_usuario(nombre, edad, email, telefono, circuito_favorito, piloto_favorito):
    con = conexion.conectar()
    sql = "INSERT INTO usuarios(nombre, edad, email, telefono, circuito_favorito, piloto_favorito)" \
    "values(?, ?, ?, ?, ?, ?)"

    cur = con.cursor()
    cur.execute(sql, (nombre, edad, email, telefono, circuito_favorito, piloto_favorito))
    con.commit()
    cur.close()
    con.close()















def dict_factory(cursor, row):
    return { columna[0]:row[i] for i,columna in enumerate(cursor.description) }




def obtener_grandes_premios_json():
    con = conexion.conectar()
    sql = "SELECT * FROM grandes_premios ORDER BY id DESC"
    con.row_factory = dict_factory 
    cur = con.cursor()
    cur.execute(sql)
    grandesPremios = cur.fetchall()
    cur.close()
    con.close()
    return grandesPremios





def obtener_gran_premio_por_id(id):
    con = conexion.conectar()
    sql = "SELECT * FROM grandes_premios WHERE id = ?"
    con.row_factory = dict_factory 
    cur = con.cursor()
    cur.execute(sql, (id,)) # la coma es necesaria para quie python entienda que los parentesis hacen tupla
    granPremio = cur.fetchone()
    cur.close()
    con.close()
    return granPremio





def registrar_reserva_gran_premio(data):
    con = conexion.conectar()
    sql = """
    INSERT INTO reservas (
        nombre, apellidos, email, telefono,
        numero_tarjeta, pass, cant_personas, id_gran_premio
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """
    cur = con.cursor()

    reserva = data.get("reserva") or data or {}
    raw_id_gp = (
        data.get("id_gran_premio")
        or data.get("idGranPremio")
        or data.get("id")
        or reserva.get("id_gran_premio")
        or reserva.get("idGranPremio")
    )
    id_gran_premio = int(raw_id_gp) if raw_id_gp and int(raw_id_gp) > 0 else None
    cant_personas = reserva.get("cant_personas") or reserva.get("cant_presonas")

    cur.execute(sql, (
        reserva.get("nombre"),
        reserva.get("apellidos"),
        reserva.get("email"),
        reserva.get("telefono"),
        reserva.get("numero_tarjeta"),
        reserva.get("pass"),
        cant_personas,
        id_gran_premio
    ))
    con.commit()
    last_id = cur.lastrowid
    cur.close()
    con.close()
    return last_id # devuelve la id generada






def actualizar_gran_premio(id, nombre, circuito, pais, fecha, vueltas, longitud, estado, ganador, vuelta_rapida, precio_entrada):
    con = conexion.conectar()
    sql = """
        UPDATE grandes_premios
        SET nombre = ?, circuito = ?, pais = ?, fecha = ?, vueltas = ?, longitud = ?, estado = ?, ganador = ?, vuelta_rapida = ?, precio_entrada = ?
        WHERE id = ?
    """
    cur = con.cursor()
    cur.execute(sql, (nombre, circuito, pais, fecha, vueltas, longitud, estado, ganador, vuelta_rapida, precio_entrada, id))
    con.commit()
    cur.close()
    con.close()





def borrar_gran_premio(id):
    con = conexion.conectar()
    sql = "DELETE FROM grandes_premios WHERE id = ?"
    cur = con.cursor()
    cur.execute(sql, (id,))
    con.commit()
    cur.close()
    con.close()






def borrar_reserva(id):
    con = conexion.conectar()
    sql = "DELETE FROM reservas WHERE id = ?"
    cur = con.cursor()
    cur.execute(sql, (id,))
    con.commit()
    cur.close()
    con.close()




def obtener_reserva_por_id(id):
    con = conexion.conectar()
    sql = "SELECT * FROM reservas WHERE id = ?"
    con.row_factory = dict_factory
    cur = con.cursor()
    cur.execute(sql, (id,))
    reserva = cur.fetchone()
    cur.close()
    con.close()
    return reserva


def actualizar_reserva(id, nombre, apellidos, email, telefono, numero_tarjeta, pass_reserva, cant_personas, id_gran_premio):
    con = conexion.conectar()
    sql = """
        UPDATE reservas
        SET nombre = ?, apellidos = ?, email = ?, telefono = ?,
            numero_tarjeta = ?, pass = ?, cant_personas = ?, id_gran_premio = ?
        WHERE id = ?
    """
    cur = con.cursor()
    cur.execute(sql, (
        nombre, apellidos, email, telefono,
        numero_tarjeta, pass_reserva, cant_personas, id_gran_premio, id
    ))
    con.commit()
    cur.close()
    con.close()