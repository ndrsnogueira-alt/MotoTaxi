# 🏍️ MotoTaxi - Aplicación de Transporte en Moto Taxis

Una aplicación completa tipo Uber para servicios de transporte en moto taxis, construida con Django, React y React Native.

## 📋 Características

### General
- ✅ Registro y autenticación de usuarios (Pasajeros, Conductores, Administradores)
- ✅ Sistema de ubicación en tiempo real
- ✅ Calificaciones y reseñas
- ✅ Chat en tiempo real
- ✅ Sistema de pagos con Stripe
- ✅ Billetera digital
- ✅ Panel administrativo completo

### Para Pasajeros
- 🚗 Solicitar viajes desde ubicación actual
- 🗺️ Seleccionar destino en mapa interactivo
- 💵 Múltiples métodos de pago
- ⭐ Calificar conductores
- 📱 Historial de viajes
- 🔔 Notificaciones en tiempo real

### Para Conductores
- 📍 Aceptar/rechazar viajes
- 🗺️ Navegación GPS
- 💰 Seguimiento de ingresos
- ⭐ Calificación del perfil
- 🎖️ Verificación de documentos
- 🚨 Modo en línea/fuera de línea

### Administración
- 📊 Dashboard de estadísticas
- 👥 Gestión de usuarios
- 🚦 Monitoreo de viajes
- 💳 Gestión de pagos
- 📋 Verificación de documentos
- 🚫 Bloqueo de usuarios

## 🏗️ Estructura del Proyecto

```
MotoTaxi/
├── backend/                    # API Django REST
│   ├── mototaxi_api/
│   │   ├── users/             # Gestión de usuarios
│   │   ├── rides/             # Gestión de viajes
│   │   ├── payments/          # Procesamiento de pagos
│   │   ├── ratings/           # Sistema de calificaciones
│   │   └── admin_panel/       # Panel administrativo
│   ├── requirements.txt
│   └── manage.py
├── frontend-web/              # React Web
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── store/
│   │   └── styles/
│   └── package.json
├── frontend-mobile/           # React Native
│   ├── src/
│   │   ├── screens/
│   │   ├── components/
│   │   ├── services/
│   │   └── store/
│   └── package.json
├── .env.example
├── .gitignore
└── README.md
```

## 🚀 Instalación y Configuración

### Requisitos Previos
- Python 3.9+
- Node.js 16+
- PostgreSQL 12+
- Redis 6+

### Backend Setup

1. **Crear entorno virtual:**
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

2. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

3. **Configurar base de datos:**
```bash
# Crear base de datos PostgreSQL
createdb mototaxi

# Aplicar migraciones
python manage.py makemigrations
python manage.py migrate
```

4. **Crear superusuario:**
```bash
python manage.py createsuperuser
```

5. **Ejecutar servidor:**
```bash
python manage.py runserver
```

El API estará disponible en `http://localhost:8000`

### Frontend Web Setup

1. **Instalar dependencias:**
```bash
cd frontend-web
npm install
```

2. **Configurar variables de entorno:**
Crear archivo `.env` en `frontend-web/`:
```
REACT_APP_API_URL=http://localhost:8000/api
```

3. **Ejecutar servidor de desarrollo:**
```bash
npm start
```

La aplicación estará disponible en `http://localhost:3000`

### Frontend Móvil Setup

1. **Instalar dependencias:**
```bash
cd frontend-mobile
npm install
```

2. **Para Android:**
```bash
npm run android
```

3. **Para iOS:**
```bash
npm run ios
```

## 📡 API Endpoints

### Usuarios
- `POST /api/users/register/` - Registrar nuevo usuario
- `POST /api/users/token/` - Obtener token JWT
- `GET /api/users/me/` - Información del usuario actual
- `POST /api/users/update_location/` - Actualizar ubicación
- `POST /api/users/toggle_online_status/` - Cambiar estado online

### Viajes
- `POST /api/rides/rides/request_ride/` - Solicitar nuevo viaje
- `GET /api/rides/rides/my_rides/` - Obtener mis viajes
- `GET /api/rides/rides/available_rides/` - Viajes disponibles (conductores)
- `POST /api/rides/rides/{id}/accept_ride/` - Aceptar viaje
- `POST /api/rides/rides/{id}/start_ride/` - Iniciar viaje
- `POST /api/rides/rides/{id}/complete_ride/` - Completar viaje
- `POST /api/rides/rides/{id}/cancel_ride/` - Cancelar viaje

### Pagos
- `POST /api/payments/payments/process_payment/` - Procesar pago
- `GET /api/payments/wallet/my_wallet/` - Obtener mi billetera
- `POST /api/payments/wallet/add_balance/` - Agregar saldo
- `GET /api/payments/wallet/transactions/` - Historial de transacciones

### Calificaciones
- `POST /api/ratings/ratings/rate_driver/` - Calificar conductor
- `POST /api/ratings/ratings/rate_passenger/` - Calificar pasajero
- `POST /api/ratings/reviews/create_review/` - Crear reseña
- `GET /api/ratings/reviews/my_reviews/` - Mis reseñas

### Panel Administrativo
- `GET /api/admin/stats/dashboard/` - Estadísticas del sistema
- `GET /api/admin/stats/pending_verifications/` - Documentos pendientes
- `POST /api/admin/stats/verify_document/` - Verificar documento
- `POST /api/admin/stats/block_user/` - Bloquear usuario
- `POST /api/admin/stats/unblock_user/` - Desbloquear usuario

## 🔐 Seguridad

- ✅ Autenticación JWT
- ✅ CORS configurado
- ✅ Contraseñas hasheadas
- ✅ Validación de documentos
- ✅ Rate limiting (implementar)
- ✅ Encriptación de datos sensibles (implementar)

## 📦 Tecnologías Utilizadas

### Backend
- Django 4.2
- Django REST Framework
- PostgreSQL
- Redis
- Celery
- Stripe API
- WebSockets (Channels)

### Frontend Web
- React 18
- React Router
- Zustand (State Management)
- Axios
- Tailwind CSS
- Leaflet (Mapas)
- Recharts (Gráficos)

### Frontend Móvil
- React Native 0.72
- React Navigation
- Axios
- React Native Maps
- Geolocation Service

## 🤝 Contribución

Para contribuir al proyecto:
1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la licencia MIT. Ver `LICENSE` para más detalles.

## 📧 Contacto

Para preguntas o sugerencias, contacta a través de:
- Email: info@mototaxi.com
- Issues: Abre un issue en el repositorio

## 🗺️ Roadmap

- [ ] Implementar chat en tiempo real
- [ ] Sistema de promociones y códigos descuento
- [ ] Historial detallado de viajes
- [ ] Estadísticas personalizadas
- [ ] Integración con más métodos de pago
- [ ] Aplicación de escritorio
- [ ] Internacionalización multiidioma
- [ ] Modo oscuro

---

**MotoTaxi** - Haciendo el transporte más accesible 🏍️
