# MotoTaxi - Instrucciones de Configuración

Este archivo contiene instrucciones personalizadas para el desarrollo de MotoTaxi.

## 🎯 Objetivos del Proyecto

- Crear una aplicación tipo Uber para transporte en moto taxis
- Stack: Django + React + React Native
- Base de datos: PostgreSQL
- Pagos: Stripe
- Geolocalización en tiempo real

## 📁 Estructura

```
MotoTaxi/
├── backend/              # API Django REST
├── frontend-web/         # React Web
├── frontend-mobile/      # React Native
├── .env                 # Variables de entorno
├── .gitignore          # Archivos ignorados
└── README.md           # Documentación
```

## 🚀 Próximos Pasos

1. **Backend**: Configurar PostgreSQL, Redis y crear migraciones
2. **Frontend Web**: Terminar las páginas principales
3. **Frontend Móvil**: Implementar navegación y mapas
4. **Integración**: Conectar todos los servicios

## 📝 Notas Importantes

- Cambiar SECRET_KEY en .env antes de producción
- Configurar credenciales de Stripe
- Implementar sistema de chat
- Añadir pruebas unitarias

## 🔧 Comandos Útiles

### Backend
```bash
cd backend
python manage.py runserver
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### Frontend Web
```bash
cd frontend-web
npm start
npm build
```

### Frontend Móvil
```bash
cd frontend-mobile
npm start
npm run android
npm run ios
```

---

**Proyecto iniciado**: 2024
**Equipo**: Desarrollo Full Stack
