# MotoTaxi - Backend

API REST para la aplicación de transporte en moto taxis.

## Requisitos

- Python 3.9+
- PostgreSQL 12+
- Redis 6+

## Instalación

1. Crear entorno virtual:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

2. Instalar dependencias:
```bash
pip install -r requirements.txt
```

3. Crear archivo .env:
```bash
cp .env.example .env
```

4. Configurar base de datos:
```bash
createdb mototaxi
python manage.py migrate
```

5. Crear superusuario:
```bash
python manage.py createsuperuser
```

6. Ejecutar servidor:
```bash
python manage.py runserver
```

## Estructura

- **mototaxi_api/users** - Gestión de usuarios y autenticación
- **mototaxi_api/rides** - Gestión de viajes
- **mototaxi_api/payments** - Procesamiento de pagos
- **mototaxi_api/ratings** - Calificaciones y reseñas
- **mototaxi_api/admin_panel** - Panel administrativo

## Documentación

Para más información, ver README.md en la raíz del proyecto.
