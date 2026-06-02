# 📑 Índice de Proyecto - MotoTaxi

## 📂 Estructura Completa

```
MotoTaxi/
│
├── 📁 backend/
│   ├── 📁 mototaxi_api/
│   │   ├── users/              ✅ Gestión de usuarios
│   │   ├── rides/              ✅ Gestión de viajes
│   │   ├── payments/           ✅ Procesamiento de pagos
│   │   ├── ratings/            ✅ Calificaciones y reseñas
│   │   ├── admin_panel/        ✅ Panel administrativo
│   │   ├── settings.py         ✅ Configuración Django
│   │   ├── urls.py             ✅ URLs principales
│   │   ├── wsgi.py             ✅ WSGI config
│   │   └── asgi.py             ✅ ASGI config (WebSockets)
│   ├── requirements.txt        ✅ Dependencias
│   ├── manage.py              ✅ Gestor Django
│   └── README.md              ✅ Documentación backend
│
├── 📁 frontend-web/
│   ├── 📁 public/
│   │   └── index.html         ✅ Archivo HTML principal
│   ├── 📁 src/
│   │   ├── components/        ✅ Componentes React
│   │   ├── pages/             ✅ Páginas principales
│   │   ├── services/          ✅ Servicios API
│   │   ├── store/             ✅ Zustand store
│   │   ├── styles/            ✅ CSS Tailwind
│   │   ├── App.js             ✅ Componente principal
│   │   └── index.js           ✅ Entry point
│   ├── package.json           ✅ Dependencias npm
│   └── README.md              ✅ Documentación frontend
│
├── 📁 frontend-mobile/
│   ├── 📁 src/
│   │   ├── screens/           ✅ Pantallas React Native
│   │   ├── components/        ✅ Componentes
│   │   ├── services/          ✅ Servicios API
│   │   ├── store/             ✅ Estado global
│   │   └── App.js             ✅ Componente principal
│   ├── package.json           ✅ Dependencias npm
│   └── README.md              ✅ Documentación móvil
│
├── 📁 .github/
│   └── copilot-instructions.md  ✅ Instrucciones personalizadas
│
├── .env                       ✅ Variables de entorno
├── .env.example               ✅ Ejemplo de variables
├── .gitignore                 ✅ Archivos ignorados
├── README.md                  ✅ Documentación principal
├── QUICKSTART.md              ✅ Guía rápida
├── API_DOCUMENTATION.md       ✅ Documentación de API
└── PROJECT_STRUCTURE.md       📄 Este archivo

```

## 🎯 Módulos Principales

### Backend Django

#### 1. **Users** (`backend/mototaxi_api/users/`)
- `models.py` - Modelo de Usuario extendido y Documentos
- `serializers.py` - Serializadores para API
- `views.py` - Endpoints de usuarios
- `urls.py` - Rutas de usuarios
- `admin.py` - Panel admin customizado

**Funcionalidades:**
- Registro y autenticación
- Roles (pasajero, conductor, admin)
- Gestión de documentos
- Ubicación en tiempo real
- Calificaciones

#### 2. **Rides** (`backend/mototaxi_api/rides/`)
- `models.py` - Modelos de Ride y RideTracking
- `serializers.py` - Serializadores
- `views.py` - Endpoints de viajes
- `urls.py` - Rutas

**Funcionalidades:**
- Solicitar viajes
- Aceptar/rechazar viajes
- Iniciar/completar viajes
- Rastreo en tiempo real
- Cancelación con razón

#### 3. **Payments** (`backend/mototaxi_api/payments/`)
- `models.py` - Modelos de Payment, Wallet, WalletTransaction
- `serializers.py` - Serializadores
- `views.py` - Endpoints de pagos
- `urls.py` - Rutas

**Funcionalidades:**
- Procesamiento de pagos Stripe
- Billetera digital
- Historial de transacciones
- Múltiples métodos de pago
- Comisiones automáticas

#### 4. **Ratings** (`backend/mototaxi_api/ratings/`)
- `models.py` - Modelos de Rating y Review
- `serializers.py` - Serializadores
- `views.py` - Endpoints de calificaciones
- `urls.py` - Rutas

**Funcionalidades:**
- Calificación bidireccional
- Reseñas detalladas
- Múltiples criterios (limpieza, seguridad, comunicación)
- Promedio de ratings

#### 5. **Admin Panel** (`backend/mototaxi_api/admin_panel/`)
- `models.py` - Modelos de AdminLog y SystemStats
- `serializers.py` - Serializadores
- `views.py` - Endpoints administrativos
- `urls.py` - Rutas

**Funcionalidades:**
- Dashboard de estadísticas
- Verificación de documentos
- Bloqueo/desbloqueo de usuarios
- Logs de administración
- Monitoreo de sistema

### Frontend Web React

#### Estructura de Componentes
- **Navbar** - Barra de navegación
- **PrivateRoute** - Rutas protegidas
- Componentes adicionales por página

#### Páginas
- **LoginPage** - Inicio de sesión
- **RegisterPage** - Registro
- **PassengerDashboard** - Dashboard pasajero
- **DriverDashboard** - Dashboard conductor
- **AdminDashboard** - Panel administrativo
- **ProfilePage** - Perfil de usuario
- **RideDetailsPage** - Detalles del viaje

#### Servicios
- **authStore.js** - Gestión de autenticación (Zustand)
- **ridesService.js** - Servicio de viajes (Axios)

#### Estilos
- Tailwind CSS
- CSS personalizado

### Frontend Móvil React Native

#### Pantallas
- **LoginScreen** - Autenticación
- **RegisterScreen** - Registro
- **PassengerHomeScreen** - Inicio pasajero
- **DriverHomeScreen** - Inicio conductor
- **ProfileScreen** - Perfil

#### Navegación
- Stack Navigator (autenticación)
- Bottom Tab Navigator (navegación principal)

#### Capacidades
- Mapas interactivos
- Geolocalización GPS
- Notificaciones push
- Chat en tiempo real

---

## 📊 Resumen de Características

### ✅ Implementado

- [x] Autenticación JWT
- [x] Modelos de base de datos
- [x] API REST completa
- [x] Admin panel Django
- [x] Interfaz web React
- [x] App móvil React Native (estructura)
- [x] Gestión de pagos con Stripe
- [x] Sistema de calificaciones
- [x] Billetera digital
- [x] Documentación de API

### ⏳ Por Implementar

- [ ] WebSockets para chat
- [ ] Notificaciones push
- [ ] Mapas interactivos avanzados
- [ ] Código de referidos
- [ ] Promociones y cupones
- [ ] Tests unitarios
- [ ] Tests integración
- [ ] CI/CD pipeline
- [ ] Deploy en producción
- [ ] Estadísticas avanzadas

---

## 🔗 Enlaces Importantes

| Documento | Descripción |
|-----------|------------|
| [README.md](README.md) | Documentación general del proyecto |
| [QUICKSTART.md](QUICKSTART.md) | Guía de inicio rápido (5 minutos) |
| [API_DOCUMENTATION.md](API_DOCUMENTATION.md) | Especificación completa de endpoints |
| [backend/README.md](backend/README.md) | Setup del backend |
| [frontend-web/README.md](frontend-web/README.md) | Setup del frontend web |
| [frontend-mobile/README.md](frontend-mobile/README.md) | Setup del frontend móvil |

---

## 💻 Tecnologías

### Backend
- Django 4.2
- Django REST Framework 3.14
- PostgreSQL 12+
- Redis 6+
- Celery
- Stripe API
- Channels (WebSockets)

### Frontend Web
- React 18
- React Router 6
- Zustand
- Axios
- Tailwind CSS
- Leaflet (Mapas)
- Recharts (Gráficos)

### Frontend Móvil
- React Native 0.72
- React Navigation 6
- Axios
- React Native Maps
- Geolocation Service

---

## 🚀 Comandos Rápidos

```bash
# Backend
cd backend && python manage.py runserver

# Frontend Web
cd frontend-web && npm start

# Frontend Móvil Android
cd frontend-mobile && npm run android

# Frontend Móvil iOS
cd frontend-mobile && npm run ios
```

---

## 📞 Soporte

Para preguntas o problemas:
1. Revisa la documentación
2. Consulta los logs
3. Abre un issue en GitHub
4. Contacta al equipo de desarrollo

---

**Última actualización**: Enero 2024
**Versión**: 1.0.0 (Beta)
