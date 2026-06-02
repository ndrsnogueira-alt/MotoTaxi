# 📚 Documentación de API - MotoTaxi

## Autenticación

Todos los endpoints excepto `/register/` y `/token/` requieren autenticación con JWT.

### Obtener Token

**POST** `/api/users/token/`

```json
{
  "username": "usuario",
  "password": "contraseña"
}
```

Respuesta:
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

Header requerido:
```
Authorization: Bearer {access_token}
```

---

## 👥 Usuarios

### Registrar Usuario

**POST** `/api/users/register/`

```json
{
  "username": "usuario",
  "email": "usuario@example.com",
  "password": "contraseña",
  "first_name": "Juan",
  "last_name": "Pérez",
  "phone": "+51912345678",
  "role": "passenger"
}
```

Respuesta:
```json
{
  "id": 1,
  "username": "usuario",
  "email": "usuario@example.com",
  "role": "passenger",
  "rating": 5.0,
  "total_rides": 0
}
```

### Obtener Info del Usuario

**GET** `/api/users/me/`

Respuesta:
```json
{
  "id": 1,
  "username": "usuario",
  "email": "usuario@example.com",
  "first_name": "Juan",
  "last_name": "Pérez",
  "phone": "+51912345678",
  "role": "passenger",
  "rating": 5.0,
  "total_rides": 0,
  "created_at": "2024-01-15T10:30:00Z"
}
```

### Actualizar Ubicación

**POST** `/api/users/update_location/`

```json
{
  "latitude": -12.0464,
  "longitude": -77.0428
}
```

### Cambiar Estado Online

**POST** `/api/users/toggle_online_status/`

Respuesta:
```json
{
  "is_active_online": true
}
```

---

## 🚗 Viajes

### Solicitar Viaje (Pasajero)

**POST** `/api/rides/rides/request_ride/`

```json
{
  "pickup_address": "Calle Principal 123",
  "dropoff_address": "Av. Central 456",
  "pickup_latitude": -12.0464,
  "pickup_longitude": -77.0428,
  "dropoff_latitude": -12.0500,
  "dropoff_longitude": -77.0450,
  "special_requests": "Manejo cuidadoso por favor"
}
```

Respuesta:
```json
{
  "id": 1,
  "passenger": 1,
  "driver": null,
  "pickup_address": "Calle Principal 123",
  "dropoff_address": "Av. Central 456",
  "status": "pending",
  "estimated_distance": 2.5,
  "estimated_time": 15,
  "estimated_fare": "12.50",
  "requested_at": "2024-01-15T10:30:00Z"
}
```

### Obtener Mis Viajes

**GET** `/api/rides/rides/my_rides/`

### Obtener Viajes Disponibles (Conductor)

**GET** `/api/rides/rides/available_rides/`

### Aceptar Viaje (Conductor)

**POST** `/api/rides/rides/{ride_id}/accept_ride/`

### Iniciar Viaje

**POST** `/api/rides/rides/{ride_id}/start_ride/`

### Completar Viaje

**POST** `/api/rides/rides/{ride_id}/complete_ride/`

### Cancelar Viaje

**POST** `/api/rides/rides/{ride_id}/cancel_ride/`

```json
{
  "reason": "Cambié de opinión"
}
```

### Rastrear Ubicación

**POST** `/api/rides/tracking/track_location/`

```json
{
  "ride_id": 1,
  "latitude": -12.0464,
  "longitude": -77.0428
}
```

---

## 💳 Pagos

### Procesar Pago

**POST** `/api/payments/payments/process_payment/`

```json
{
  "ride_id": 1,
  "payment_method": "card"
}
```

Métodos: `card`, `cash`, `wallet`

Respuesta:
```json
{
  "id": 1,
  "ride": 1,
  "amount": "12.50",
  "payment_method": "card",
  "status": "completed",
  "client_secret": "pi_1234567890"
}
```

### Obtener Mi Billetera

**GET** `/api/payments/wallet/my_wallet/`

Respuesta:
```json
{
  "id": 1,
  "user": 1,
  "balance": "100.50",
  "total_credited": "500.00",
  "total_spent": "399.50"
}
```

### Agregar Saldo

**POST** `/api/payments/wallet/add_balance/`

```json
{
  "amount": "50.00"
}
```

### Historial de Transacciones

**GET** `/api/payments/wallet/transactions/`

---

## ⭐ Calificaciones

### Calificar Conductor

**POST** `/api/ratings/ratings/rate_driver/`

```json
{
  "ride_id": 1,
  "rating": 5,
  "comment": "Excelente servicio, muy profesional"
}
```

### Calificar Pasajero

**POST** `/api/ratings/ratings/rate_passenger/`

```json
{
  "ride_id": 1,
  "rating": 4,
  "comment": "Pasajero respetuoso"
}
```

### Crear Reseña

**POST** `/api/ratings/reviews/create_review/`

```json
{
  "rated_user": 2,
  "rating": 5,
  "comment": "Excelente conductor",
  "cleanliness": 5,
  "safety": 5,
  "communication": 4
}
```

### Mis Reseñas

**GET** `/api/ratings/reviews/my_reviews/`

### Reseñas de un Usuario

**GET** `/api/ratings/reviews/users/{user_id}/user_reviews/`

---

## 🔧 Panel Administrativo

### Dashboard

**GET** `/api/admin/stats/dashboard/`

Respuesta:
```json
{
  "total_users": 150,
  "total_passengers": 100,
  "total_drivers": 50,
  "total_rides": 500,
  "total_revenue": "5000.00",
  "average_rating": 4.7,
  "active_rides": 5
}
```

### Documentos Pendientes

**GET** `/api/admin/stats/pending_verifications/`

### Verificar Documento

**POST** `/api/admin/stats/verify_document/`

```json
{
  "document_id": 1
}
```

### Bloquear Usuario

**POST** `/api/admin/stats/block_user/`

```json
{
  "user_id": 5,
  "reason": "Violación de términos de servicio"
}
```

### Desbloquear Usuario

**POST** `/api/admin/stats/unblock_user/`

```json
{
  "user_id": 5
}
```

---

## 🔴 Códigos de Error

| Código | Descripción |
|--------|-------------|
| 200 | OK - Solicitud exitosa |
| 201 | Created - Recurso creado |
| 400 | Bad Request - Error en la solicitud |
| 401 | Unauthorized - No autenticado |
| 403 | Forbidden - No autorizado |
| 404 | Not Found - Recurso no encontrado |
| 500 | Internal Server Error - Error del servidor |

---

## 📊 Modelos de Datos

### User
- `id` - ID único
- `username` - Nombre de usuario
- `email` - Correo electrónico
- `phone` - Teléfono
- `role` - Rol (passenger, driver, admin)
- `rating` - Calificación promedio
- `latitude` - Latitud actual
- `longitude` - Longitud actual
- `is_active_online` - Estado online

### Ride
- `id` - ID único
- `passenger` - ID del pasajero
- `driver` - ID del conductor
- `status` - Estado del viaje
- `estimated_fare` - Tarifa estimada
- `pickup_address` - Dirección de partida
- `dropoff_address` - Dirección de destino
- `requested_at` - Hora de solicitud

### Payment
- `id` - ID único
- `ride` - ID del viaje
- `amount` - Monto
- `payment_method` - Método de pago
- `status` - Estado

### Review
- `id` - ID único
- `rated_user` - Usuario calificado
- `rater_user` - Usuario que califica
- `rating` - Calificación (1-5)
- `comment` - Comentario

---

**Última actualización**: Enero 2024
