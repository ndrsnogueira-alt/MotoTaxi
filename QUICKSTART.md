# 🚀 Guía de Inicio Rápido - MotoTaxi

## ⚡ 5 Minutos para empezar

### 1. Clonar el Repositorio

```bash
git clone <url-del-repositorio>
cd MotoTaxi
```

### 2. Configurar Backend

```bash
# Crear entorno virtual
cd backend
python -m venv venv

# Activar entorno (Windows)
venv\Scripts\activate

# Activar entorno (Linux/Mac)
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar base de datos
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser

# Ejecutar servidor
python manage.py runserver
```

Backend disponible en: http://localhost:8000

### 3. Configurar Frontend Web

```bash
# En otra terminal
cd frontend-web
npm install
npm start
```

Frontend disponible en: http://localhost:3000

### 4. Probar la Aplicación

1. Ir a http://localhost:3000
2. Registrar nuevo usuario
3. Iniciar sesión
4. ¡Solicitar un viaje!

---

## 📱 Para la App Móvil

### Android
```bash
cd frontend-mobile
npm install
npm run android
```

### iOS
```bash
cd frontend-mobile
npm install
npm run ios
```

---

## 🔧 Requisitos Instalados

✅ Python 3.9+
✅ Node.js 16+
✅ PostgreSQL 12+ (necesario configurar)
✅ Redis 6+ (opcional, para características avanzadas)

---

## 📍 Primeros Pasos

### 1. Crear Usuarios de Prueba

```bash
# Superusuario ya creado con createsuperuser

# Para crear más usuarios, ir al panel de admin
http://localhost:8000/admin
```

### 2. Probar la API

```bash
# Obtener token
curl -X POST http://localhost:8000/api/users/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password"}'

# Usar token
curl -H "Authorization: Bearer YOUR_TOKEN" \
  http://localhost:8000/api/users/me/
```

### 3. Explorar el Admin Panel

http://localhost:8000/admin

---

## 🐛 Solución de Problemas

### Error: "Database does not exist"
```bash
# Crear base de datos
createdb mototaxi

# Aplicar migraciones
python manage.py migrate
```

### Error: "No module named 'rest_framework'"
```bash
# Reinstalar dependencias
pip install -r requirements.txt
```

### Error: "Cannot find module" en React
```bash
# Limpiar y reinstalar
rm -rf node_modules package-lock.json
npm install
```

### Puerto 8000 ya en uso
```bash
# Usar otro puerto
python manage.py runserver 8001
```

### Puerto 3000 ya en uso
```bash
# Usar otro puerto
npm start -- --port 3001
```

---

## 📚 Documentación Completa

- [README.md](README.md) - Documentación general
- [API_DOCUMENTATION.md](API_DOCUMENTATION.md) - Endpoints de API
- [backend/README.md](backend/README.md) - Setup del backend
- [frontend-web/README.md](frontend-web/README.md) - Setup del frontend web
- [frontend-mobile/README.md](frontend-mobile/README.md) - Setup del frontend móvil

---

## 🎯 Próximos Pasos

1. **Configurar Stripe**
   - Obtener API keys de Stripe
   - Actualizar .env con las claves

2. **Configurar PostgreSQL**
   - Instalar PostgreSQL
   - Crear base de datos mototaxi
   - Actualizar credenciales en .env

3. **Instalar Redis** (opcional)
   - Para mensajería en tiempo real
   - Para cache

4. **Completar Frontend**
   - Implementar mapas interactivos
   - Conectar WebSockets para chat
   - Añadir más funcionalidades

---

## 💡 Consejos

- Mantén la terminal del backend y frontend abiertas
- Revisa los logs en ambas terminales para depuración
- Usa el panel de admin para gestionar datos
- Lee la documentación de API antes de usar endpoints
- Backup de la base de datos regularmente

---

**¡Bienvenido a MotoTaxi! Feliz codificación 🏍️**
