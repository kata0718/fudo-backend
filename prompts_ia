# Bitácora de uso de IA – Hito 4 Fudo REST (TI3041)

**Herramienta utilizada:** Claude (Anthropic).

**Formato de cada registro:** RTCF (Rol, Tarea, Contexto, Formato), más el resultado y la verificación propia.

**Repositorio:** https://github.com/kata0718/fudo-backend

---

## Prompt 1 – Planificación a partir de la pauta

- **Rol:** Asistente de apoyo en desarrollo Back-End con Django REST Framework.
- **Tarea:** Consultar sobre la organización y estructura del back-end del Hito 4 a partir de la rúbrica, la guía de evaluación y las láminas del profesor.
- **Contexto:** Evaluación sumativa de Programación Back End (TI3041, INACAP). El front en Vite (puerto 5173) no se puede modificar y mi API Django (puerto 8000) debe cumplir su contrato JSON y de seguridad JWT.
- **Formato:** Orientación sobre la estructura de carpetas y archivos del proyecto.
- **Resultado y verificación propia:** Claude me ayudó a comprender cómo organizar la estructura inicial del proyecto. Yo revisé los 12 indicadores de la rúbrica, cloné y levanté el front del profesor y creé el proyecto `fudo-backend` en mi computador. Al probar el Front-End descubrí que utilizaba `id` y no `codigo` para identificar los platos, por lo que corregí el modelo para que coincidiera con lo que realmente necesitaba el front.

---

## Prompt 2 – Entorno, CORS y multimedia

- **Rol:** Asistente de apoyo en configuración de Django.
- **Tarea:** Consultar sobre la estructura de la configuración de `settings.py`.
- **Contexto:** Proyecto `config` con la app `menu`, entorno `.venv` y paquetes djangorestframework, django-cors-headers, djangorestframework-simplejwt y pillow. El front corre en `http://localhost:5173`.
- **Formato:** Orientación sobre la ubicación y estructura de las configuraciones.
- **Resultado y verificación propia:** Claude me ayudó con la estructura de algunas configuraciones. Yo creé el entorno virtual, instalé los paquetes, generé `requirements.txt` y configuré CORS, multimedia y autenticación JWT. Ejecuté `python manage.py check` y respondió sin errores. También comprobé que el front pudiera comunicarse con la API sin bloqueos CORS.

---

## Prompt 3 – Modelado de datos

- **Rol:** Asistente de apoyo en modelado de datos con Django.
- **Tarea:** Consultar sobre la estructura de los modelos `InfoRestaurante`, `CategoriaMenu` y `Plato`.
- **Contexto:** Las láminas piden una relación 1:N entre categoría (padre) y plato (hijo), con `on_delete=CASCADE` y `related_name='platos'`, además de un modelo independiente para los datos del local.
- **Formato:** Orientación sobre la organización de `models.py` y `admin.py`.
- **Resultado y verificación propia:** Claude me orientó sobre la estructura de los modelos. Yo desarrollé e incorporé los modelos al proyecto, ejecuté `makemigrations` y `migrate`, creé el superusuario y cargué en el administrador el local, 3 categorías y 8 platos con fotografía. Verifiqué que las imágenes se guardaran correctamente en `media/`.

---

## Prompt 4 – Serializadores y validaciones

- **Rol:** Asistente de apoyo en Django REST Framework.
- **Tarea:** Consultar sobre la estructura de los serializadores y las validaciones.
- **Contexto:** `PlatoSerializer` debe incluir `categoria_nombre` como `ReadOnlyField`, además de las validaciones solicitadas para el precio y el código de los platos.
- **Formato:** Orientación sobre la organización de `serializers.py`.
- **Resultado y verificación propia:** Claude me ayudó a comprender la estructura de los serializadores. Yo los implementé en el proyecto y comprobé en `/api/platos/` que cada plato mostrara `categoria_nombre` y la URL de su imagen.

---

## Prompt 5 – Endpoints REST y seguridad JWT

- **Rol:** Asistente de apoyo en desarrollo de APIs con Django REST Framework.
- **Tarea:** Consultar sobre la estructura de las vistas, rutas y permisos de la API.
- **Contexto:** Los GET de `/api/restaurante/`, `/api/categorias/` y `/api/platos/` son públicos. Las operaciones de escritura requieren autenticación mediante JWT.
- **Formato:** Orientación sobre la organización de `views.py`, `menu/urls.py` y `config/urls.py`.
- **Resultado y verificación propia:** Claude me ayudó con la estructura de los archivos. Yo implementé las vistas, rutas y permisos, utilizando `IsAuthenticatedOrReadOnly` en `PlatoViewSet` y `AllowAny` en las vistas de lectura. Comprobé que las rutas públicas cargaran correctamente y que el front mostrara el restaurante, las categorías y los platos con sus imágenes. También realicé pruebas en el sistema de Acceso Cocina, comprobando el inicio de sesión, la creación y eliminación de platos y el cambio de disponibilidad.

### Nota de seguridad

- Las operaciones de escritura requieren un token de acceso válido emitido por SimpleJWT.
- Las consultas de lectura son públicas porque el front las necesita sin iniciar sesión.
- Las credenciales no se escriben directamente en el código ni en esta bitácora.
- Comprobé el funcionamiento de los permisos y la autenticación durante las pruebas del proyecto.

---

## Prompt 6 – Git y GitHub

- **Rol:** Asistente de apoyo en el uso de Git y GitHub.
- **Tarea:** Consultar sobre la organización del repositorio y los archivos necesarios para la entrega.
- **Contexto:** El repositorio no debe incluir el entorno virtual `.venv/`, pero sí `requirements.txt`, la carpeta `media/` y la base de datos `db.sqlite3` poblada. El front del profesor no se sube.
- **Formato:** Orientación sobre la organización de archivos y comandos de Git.
- **Resultado y verificación propia:** Claude me ayudó a aclarar algunas dudas sobre la organización del repositorio. Yo creé el `.gitignore`, ejecuté los comandos de Git, realicé los commits y subí el proyecto con `git push`. Finalmente, revisé el repositorio en GitHub y comprobé que `.venv/` no estuviera incluido.

---

## Reflexión final

El proyecto fue desarrollado completamente por mí, de manera individual. Utilicé Claude únicamente como apoyo para orientarme con las estructuras iniciales de los archivos y la organización del proyecto.

La programación, configuración del entorno, creación de modelos, serializadores, vistas, rutas, autenticación, carga de datos, pruebas y publicación en GitHub fueron realizadas por mí.

Durante el desarrollo comprobé el funcionamiento de cada parte ejecutando el servidor, revisando las respuestas de la API en el navegador y probando la conexión con el Front-End. También revisé las funcionalidades implementadas para asegurarme de que cumplieran con los requisitos solicitados por el profesor.

La IA fue solamente una herramienta de orientación para las estructuras, mientras que el desarrollo y la comprobación del proyecto estuvieron a mi cargo.