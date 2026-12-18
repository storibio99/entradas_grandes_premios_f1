<div align="center">

🏁　 **FÓRMULA 1　 /　 TEMPORADA 2026**　 🏁

# Grandes Premios · Reserva de entradas

**Elige circuito, consulta el precio y reserva tu sitio en la grada.**

![Angular 22](https://img.shields.io/badge/Angular-22-DD0031?style=for-the-badge&logo=angular&logoColor=white)
![Flask](https://img.shields.io/badge/Python-Flask-191923?style=for-the-badge&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)

[Arranque](#arranque)　•　[Primera reserva](#primera-reserva)　•　[Gráficas](#gráficas)　•　[Arquitectura](#arquitectura)　•　[API](#api)　•　[Ayuda](#ayuda)

</div>

| 🏎️ Grandes Premios | 🟢 Programados | 🏁 Finalizados | 🔴 Cancelados |
| :---: | :---: | :---: | :---: |
| **28** | **22** | **2** | **4** |

El público consulta el calendario desde Angular. El equipo de administración gestiona las carreras, los usuarios y las reservas desde un panel de Flask. Ambas interfaces trabajan sobre la misma base SQLite.

> [!CAUTION]
> **Demo académica local.** Usa datos ficticios. El formulario simula una reserva sin procesar pagos. La aplicación guarda el número de tarjeta y la contraseña de reserva en claro.

## Arranque

Necesitas Python con `pip` y un navegador. La copia incluye Angular compilado, así que para probarla basta con arrancar Flask. Puedes usar Python 3.12.

### 1 · Prepara el entorno

Descarga y descomprime el proyecto. Abre una terminal en la carpeta que contiene `flask_02_admin_formula1` y `python_cliente`.

**Windows · PowerShell**

```powershell
cd flask_02_admin_formula1
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install Flask
```

**Linux o macOS**

```bash
cd flask_02_admin_formula1
python3 -m venv .venv
.venv/bin/python -m pip install Flask
```

### 2 · Comprueba las rutas de Angular

Abre [templates/index.html](flask_02_admin_formula1/templates/index.html). Si ya aparecen las rutas de la derecha, pasa al paso 3. En la plantilla original hay que sustituir las **dos** referencias al CSS y la del script.

| Buscar | Sustituir por |
| --- | --- |
| `href="styles-TAZMSP2Z.css"` | `href="/static/css/styles-TAZMSP2Z.css"` |
| `src="main-QHLNN4NO.js"` | `src="/static/js/main-QHLNN4NO.js"` |

Esto permite que Flask sirva los archivos desde `static/`. Los nombres corresponden a la compilación incluida.

### 3 · Enciende el servidor

En la misma terminal, ejecuta el comando de tu sistema y deja la ventana abierta.

| Sistema | Comando |
| --- | --- |
| Windows | `.\.venv\Scripts\python.exe flask_app.py` |
| Linux o macOS | `.venv/bin/python flask_app.py` |

### 4 · Entra en pista

| Destino | Qué deberías ver |
| --- | --- |
| [Catálogo](http://127.0.0.1:5000/) | Las tarjetas de los Grandes Premios |
| [Administración](http://127.0.0.1:5000/admin) | El inicio de sesión si aún no has entrado. Consulta `ADMIN_PASS` en [flask_app.py](flask_02_admin_formula1/flask_app.py) |
| [API del calendario](http://127.0.0.1:5000/rest/obtener-grandes-premios) | Un array JSON con las carreras |

Para detener el servidor, pulsa **Ctrl + C**. Las reservas se conservan en `model/grandes_premios.db`.

## Primera reserva

> **🇪🇸 GP de España　 ·　 Circuito de Barcelona-Cataluña**  
> 7 de junio de 2026　 /　 66 vueltas　 /　 4,657 km por vuelta　 /　 **280 € por entrada**

1. En el catálogo, busca **Gran Premio de España** y pulsa **VER DETALLES**.
2. Comprueba el circuito y el precio. Para dos personas, el coste de referencia es **2 × 280 € = 560 €**.
3. Pulsa **APUNTARME AL GRAN PREMIO**. Rellena el formulario con datos inventados y selecciona **2** personas.
4. Pulsa **REGISTRAR RESERVA**. Si la API devuelve `"ok"`, Angular vuelve al catálogo.
5. Entra en **Administración → Reservas** y comprueba que aparecen el nombre de prueba, el GP y las dos plazas. Desde ahí puedes editar o borrar la reserva.

## Gráficas

Los datos proceden de la [base SQLite incluida](flask_02_admin_formula1/model/grandes_premios.db). Son ejemplos del proyecto y no representan precios oficiales ni disponibilidad en tiempo real.

```mermaid
pie showData
    title Estado de los 28 Grandes Premios
    "Programados" : 22
    "Cancelados" : 4
    "Finalizados" : 2
```

### Las cinco entradas más caras entre las carreras programadas

```mermaid
xychart-beta
    title "Precio por persona"
    x-axis ["Mónaco", "Las Vegas", "Miami", "Abu Dabi", "Singapur"]
    y-axis "Euros" 0 --> 900
    bar [850, 780, 650, 520, 480]
```

| Posición | Gran Premio | Una entrada | Dos entradas |
| :---: | --- | ---: | ---: |
| 🥇 | Mónaco | 850 € | 1.700 € |
| 🥈 | Las Vegas | 780 € | 1.560 € |
| 🥉 | Miami | 650 € | 1.300 € |
| 04 | Abu Dabi | 520 € | 1.040 € |
| 05 | Singapur | 480 € | 960 € |

Entre las carreras programadas, la entrada más económica es la de **Hungría (230 €)**. Con el precio de una entrada de Mónaco se podrían reservar tres en Hungría y sobrarían **160 €**.

<details>
<summary><strong>Reproducir las gráficas con SQL</strong></summary>

Abre la base en un cliente SQLite y ejecuta estas consultas.

```sql
SELECT estado, COUNT(*) AS carreras
FROM grandes_premios
GROUP BY estado
ORDER BY carreras DESC;

SELECT nombre, precio_entrada, 2 * precio_entrada AS dos_entradas
FROM grandes_premios
WHERE estado = 'programado'
ORDER BY precio_entrada DESC
LIMIT 5;
```

Si la tabla está vacía, [conexion.py](flask_02_admin_formula1/model/conexion.py) inserta **30 carreras**. La base distribuida contiene **28**. Las gráficas son una instantánea y no se actualizan al editar el calendario.

</details>

## Arquitectura

```mermaid
flowchart TD
    A["Aficionado · Angular"] -->|"HTTP y JSON"| B["API REST · Flask"]
    C["Administración · Jinja"] -->|"Formularios"| D["Rutas del panel · Flask"]
    B --> E["Repositorio de Grandes Premios"]
    D --> E
    E --> F[("SQLite")]
    D -->|"Fotos de circuitos"| G["static/imagenes"]
    classDef public fill:#bd1234,color:#fff,stroke:#8c0924
    classDef storage fill:#143b58,color:#fff,stroke:#286486
    class A,C public
    class F,G storage
```

| Pieza | Dónde mirar | Responsabilidad |
| --- | --- | --- |
| Cliente | [src/app](python_cliente/src/app/) | Catálogo, detalle y formulario de reserva |
| Servicio HTTP | [servicio-grandes-premios.ts](python_cliente/src/app/servicio-grandes-premios.ts) | Envía las peticiones del cliente |
| Servidor | [flask_app.py](flask_02_admin_formula1/flask_app.py) | Rutas REST, sesiones, formularios y fotos |
| Panel | [templates](flask_02_admin_formula1/templates/) | Alta, edición y baja de carreras, gestión de reservas y alta y consulta de usuarios |
| Consultas | [repositorio_grandes_premios.py](flask_02_admin_formula1/model/repositorio_grandes_premios.py) | Lee y escribe los registros mediante SQL |
| Datos | [conexion.py](flask_02_admin_formula1/model/conexion.py) | Crea las tablas y carga los ejemplos iniciales |

Cada reserva apunta a un Gran Premio mediante `id_gran_premio`. La tabla `usuarios` guarda perfiles y preferencias por separado. El formulario de reserva recoge sus propios datos de contacto.

## API

Base local `http://127.0.0.1:5000`

| Método | Ruta | Respuesta esperada |
| --- | --- | --- |
| `GET` | `/rest/obtener-grandes-premios` | Lista de carreras en JSON |
| `GET` | [`/rest/obtener-detalles-gran-premio?id=9`](http://127.0.0.1:5000/rest/obtener-detalles-gran-premio?id=9) | Ficha del GP de España |
| `POST` | `/rest/registrar-reserva-gran-premio` | Cadena JSON `"ok"` al guardar |

<details>
<summary><strong>Probar una reserva desde Postman</strong></summary>

Selecciona **POST**, pega la URL base seguida de la ruta de registro y elige **Body → raw → JSON**. Cada envío crea una fila en la base local.

```json
{
  "id_gran_premio": 9,
  "reserva": {
    "nombre": "Demo",
    "apellidos": "Prueba",
    "email": "demo@example.org",
    "telefono": "000000000",
    "numero_tarjeta": 0,
    "pass": 0,
    "cant_personas": 2
  }
}
```

El cliente Angular envía `cant_presonas`. El repositorio acepta tanto ese nombre como `cant_personas`. El DNI del formulario no se guarda en la tabla de reservas.

</details>

## Ayuda

<details>
<summary><strong>La pantalla se queda en blanco o aparece un 404 al recargar</strong></summary>

Abre la raíz [http://127.0.0.1:5000/](http://127.0.0.1:5000/). Flask no define las rutas internas de Angular. Si la raíz tampoco carga, revisa el paso 2 y comprueba en **F12 → Red** que el JavaScript y el CSS devuelven un estado 200.

</details>

<details>
<summary><strong>Las carreras muestran la misma imagen</strong></summary>

El cliente busca una portada por identificador. Para España sería `static/imagenes/9.jpg`. Las fotos del ZIP corresponden a los identificadores 31, 32 y 33. Al faltar la portada, Angular usa `static/imagen_por_defecto/sin_imagen.jpg`. Puedes añadir una portada desde la edición del GP.

</details>

<details>
<summary><strong>Quiero modificar Angular y ver los cambios</strong></summary>

Usa Node.js 24.15 o posterior de la rama 24 y npm. Desde la raíz del proyecto ejecuta lo siguiente.

```bash
cd python_cliente
npm ci
npm run build
```

Copia el nuevo JavaScript y el CSS de `dist/python_cliente/browser/` a `static/js/` y `static/css/` del servidor. Actualiza los nombres en `templates/index.html`, incluidas las dos referencias al CSS. Si cambia el HTML generado, adapta también la plantilla.

Para trabajar con `npm start`, ten en cuenta que el servicio usa `/` y el proxy incluido escucha en `/server/`. Cambia la propiedad `servidor` a `this.servidor_local` para usar el proxy y mantén Flask en el puerto 5000. Las imágenes y el enlace de administración usan rutas independientes que también tendrás que dirigir a Flask. Vuelve a usar `/` al compilar para el servidor integrado.

</details>

## Antes de publicar

- [ ] Sustituir los datos de tarjeta por una referencia de un proveedor de pagos y eliminar las contraseñas en claro.
- [ ] Sacar las claves del código, renovar sus valores y desactivar el modo de depuración.
- [ ] Comprobar la sesión en todas las rutas de gestión. Actualmente solo `/admin` aplica `@validar_admin`.
- [ ] Sustituir los borrados por GET por operaciones protegidas contra CSRF.
- [ ] Validar en el servidor las plazas solicitadas y el estado de la carrera antes de guardar.

---

<div align="center">

**🏁　FIN DE CARRERA**　 ·　 <a href="#arranque">Volver a la salida ↑</a>

</div>
