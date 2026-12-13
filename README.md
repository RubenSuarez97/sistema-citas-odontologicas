# Sistema de Control de Citas Odontológicas

Aplicación web para gestionar la agenda de un consultorio odontológico.
Permite registrar pacientes, administrar horarios disponibles y agendar o
cancelar citas evitando choques de horario.

**Desarrollador:** Rubén Suárez — Diplomado Back-End Developer 2026

## Tecnologías

- Python 3.14
- Django 6.1
- SQLite (base de datos de desarrollo)

## Funcionalidades

- Registro de pacientes (cédula única, no se permiten duplicados)
- Gestión de horarios con estado `Disponible` / `Ocupado`
- Agendamiento de citas: un horario ocupado no puede tomarse dos veces
- Liberación automática del horario al cancelar una cita
- Panel de administración de Django para gestionar todos los datos

## Modelos de datos

| Modelo | Campos | Relación |
|--------|--------|----------|
| Paciente | nombre, apellido, cédula (única), teléfono | Uno a muchos con Cita |
| Horario | fecha, hora, estado | Uno a uno con Cita |
| Cita | paciente, horario, motivo | Tabla puente |

## Cómo levantar el proyecto paso a paso

Requisito: tener Python 3 instalado.

```bash
# 1. Clonar el repositorio
git clone https://github.com/RubenSuarez97/sistema-citas-odontologicas.git
cd sistema-citas-odontologicas

# 2. Crear y activar el entorno virtual
python3 -m venv .venv
source .venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Crear las tablas de la base de datos
python manage.py migrate

# 5. Crear un usuario administrador
python manage.py createsuperuser

# 6. Levantar el servidor
python manage.py runserver
```

Abrir en el navegador:

- `http://127.0.0.1:8000/admin` → Panel de administración (login con el
  usuario creado en el paso 5)

## Configuración

Las variables de entorno necesarias están documentadas en `.env.example`.
En desarrollo local no es necesario crear el archivo `.env`: el proyecto
usa valores por defecto seguros (`DEBUG=True` y una clave de desarrollo).

- `SECRET_KEY` — clave secreta de Django (obligatoria en producción)
- `DEBUG` — `True` en desarrollo, `False` en producción

## Estado del proyecto

- [x] Setup inicial Django + app citas
- [x] Modelos de datos y migraciones
- [x] Panel de administración funcional
- [ ] Vistas para las acciones del usuario (agendar, cancelar, ver agenda)
- [ ] Despliegue en producción
