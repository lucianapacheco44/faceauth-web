# 📚 Documentación API

## 🔐 FaceAuth API Reference

URL Base: `http://localhost:5000/api`

---

## 📋 Endpoints

### 1. Health Check

**GET** `/health`

Verificar que el servidor está activo.

**Respuesta:**
```json
{
  "status": "ok",
  "message": "FaceAuth API está activa",
  "timestamp": "2026-07-04T10:30:00"
}
```

---

### 2. Registrar Usuario

**POST** `/register`

Registrar nuevo usuario con foto facial.

**Body:**
```json
{
  "name": "Juan Pérez",
  "email": "juan@ejemplo.com",
  "photo": "data:image/jpeg;base64,..."
}
```

**Respuesta (201):**
```json
{
  "success": true,
  "message": "Usuario registrado exitosamente",
  "user_id": "abc12345",
  "timestamp": "2026-07-04T10:30:00"
}
```

**Errores:**
- 400: Faltan datos requeridos
- 500: Error al procesar imagen

---

### 3. Verificar Usuario

**POST** `/verify`

Verificar identidad mediante foto facial.

**Body:**
```json
{
  "photo": "data:image/jpeg;base64,..."
}
```

**Respuesta (200):**
```json
{
  "success": true,
  "user_id": "abc12345",
  "user_name": "Juan Pérez",
  "confidence": 95.5,
  "message": "Identidad verificada con 95.5% de confianza",
  "timestamp": "2026-07-04T10:30:00"
}
```

**Errores:**
- 400: Se requiere una foto
- 500: Error en verificación

---

### 4. Obtener Todos los Usuarios

**GET** `/users`

Obtener lista de usuarios registrados (Admin).

**Respuesta (200):**
```json
{
  "success": true,
  "users": [
    {
      "id": "abc12345",
      "name": "Juan Pérez",
      "email": "juan@ejemplo.com",
      "status": "active",
      "verification_count": 5,
      "created_at": "2026-07-04T10:00:00"
    }
  ],
  "total": 1
}
```

---

### 5. Obtener Usuario por ID

**GET** `/user/{user_id}`

Obtener información de un usuario específico.

**Parámetros:**
- `user_id`: ID del usuario

**Respuesta (200):**
```json
{
  "success": true,
  "user": {
    "id": "abc12345",
    "name": "Juan Pérez",
    "email": "juan@ejemplo.com",
    "status": "active",
    "verification_count": 5,
    "created_at": "2026-07-04T10:00:00"
  }
}
```

**Errores:**
- 404: Usuario no encontrado

---

### 6. Obtener Reportes

**GET** `/reports`

Obtener reportes de verificaciones (Admin).

**Respuesta (200):**
```json
{
  "success": true,
  "reports": [
    {
      "timestamp": "2026-07-04T10:30:00",
      "event": "VERIFICATION_ATTEMPT",
      "user_id": "abc12345",
      "user_name": "Juan Pérez",
      "confidence": 95.5,
      "status": "verified"
    }
  ],
  "total": 1
}
```

---

### 7. Obtener Estadísticas

**GET** `/statistics`

Obtener estadísticas del sistema.

**Respuesta (200):**
```json
{
  "success": true,
  "statistics": {
    "total_users": 10,
    "total_verifications": 50,
    "successful_verifications": 48,
    "failed_verifications": 2,
    "success_rate": 96.0,
    "timestamp": "2026-07-04T10:30:00"
  }
}
```

---

## 🔄 Flujo de Uso Típico

### 1. Registrar Usuario
```bash
curl -X POST http://localhost:5000/api/register \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Juan Pérez",
    "email": "juan@ejemplo.com",
    "photo": "data:image/jpeg;base64,..."
  }'
```

### 2. Verificar Usuario
```bash
curl -X POST http://localhost:5000/api/verify \
  -H "Content-Type: application/json" \
  -d '{
    "photo": "data:image/jpeg;base64,..."
  }'
```

### 3. Obtener Estadísticas
```bash
curl -X GET http://localhost:5000/api/statistics
```

---

## 🛡️ Códigos de Estado HTTP

| Código | Significado |
|--------|-------------|
| 200 | OK - Solicitud exitosa |
| 201 | Created - Recurso creado |
| 400 | Bad Request - Datos inválidos |
| 404 | Not Found - Recurso no encontrado |
| 500 | Server Error - Error interno |

---

## 📤 Formato de Foto (Base64)

Las fotos deben enviarse en formato base64 con prefijo de tipo MIME:

```
data:image/jpeg;base64,/9j/4AAQSkZJRgABA...
```

---

## ⏱️ Tiempos de Respuesta

- Registro: ~500ms (incluye extracción de encoding)
- Verificación: ~300ms
- Obtener usuarios: ~100ms
- Estadísticas: ~100ms

---

¿Necesitas ayuda? Revisa [GUIA_USUARIO.md](./GUIA_USUARIO.md) 📖