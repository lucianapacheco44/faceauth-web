# 📥 Guía de Instalación

## Requisitos Previos

- Python 3.9 o superior
- Node.js 16 o superior
- npm o yarn
- Git
- Cámara web (para captura facial)

---

## 🔧 Instalación Backend (Python + Flask)

### 1. Clonar repositorio
```bash
git clone https://github.com/lucianapacheco44/faceauth-web.git
cd faceauth-web
```

### 2. Crear entorno virtual
```bash
cd backend
python -m venv venv
```

### 3. Activar entorno virtual

**En Linux/Mac:**
```bash
source venv/bin/activate
```

**En Windows:**
```bash
venv\Scripts\activate
```

### 4. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 5. Configurar variables de entorno
```bash
cp .env.example .env
```

Edita el archivo `.env` con tus valores:
```
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=tu-clave-secreta-aqui
```

### 6. Ejecutar servidor
```bash
python app.py
```

El servidor estará disponible en: **http://localhost:5000**

---

## ⚛️ Instalación Frontend (React)

### 1. Navegar a carpeta frontend
```bash
cd ../frontend
```

### 2. Instalar dependencias
```bash
npm install
```

### 3. Crear archivo .env
```bash
cp .env.example .env
```

Edita el archivo `.env`:
```
REACT_APP_API_URL=http://localhost:5000/api
```

### 4. Ejecutar aplicación
```bash
npm start
```

La aplicación estará disponible en: **http://localhost:3000**

---

## 🚀 Verificar Instalación

### Backend
```bash
curl http://localhost:5000/api/health
```

Respuesta esperada:
```json
{
  "status": "ok",
  "message": "FaceAuth API está activa",
  "timestamp": "2026-07-04T10:30:00"
}
```

### Frontend
Visita http://localhost:3000 y deberías ver la aplicación.

---

## 🐛 Solución de Problemas

### Error: "face_recognition no se instala"

**Solución:**
```bash
# En Linux
sudo apt-get install cmake
pip install cmake
pip install dlib
pip install face-recognition

# En Mac
brew install cmake
pip install dlib
pip install face-recognition

# En Windows (usar Anaconda)
conda install -c conda-forge dlib
pip install face-recognition
```

### Error: "Puerto 5000 ya está en uso"

**Solución:**
```bash
# Cambiar puerto en app.py
app.run(debug=True, host='0.0.0.0', port=5001)  # Usar 5001
```

### Error: "No se detecta la cámara"

**Solución:**
- Verifica que tu dispositivo tenga cámara
- Revisa permisos de cámara en el navegador
- Intenta usar HTTP en lugar de HTTPS

---

## 📚 Próximos Pasos

1. Lee la [Guía de Uso](./GUIA_USUARIO.md)
2. Revisa la [Documentación API](./API.md)
3. Prueba el sistema con el [Demo](../frontend/)

¡Listo! Tu sistema FaceAuth está instalado y funcionando. 🎉