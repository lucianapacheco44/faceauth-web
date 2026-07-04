from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
from face_recognition_module import FaceRecognitionSystem
import json
from datetime import datetime

load_dotenv()

app = Flask(__name__)
CORS(app)

# Configuración
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Inicializar sistema de reconocimiento facial
face_system = FaceRecognitionSystem()

# ==================== RUTAS API ====================

@app.route('/api/health', methods=['GET'])
def health():
    """Verificar que el servidor está activo"""
    return jsonify({
        'status': 'ok',
        'message': 'FaceAuth API está activa',
        'timestamp': datetime.now().isoformat()
    }), 200

@app.route('/api/register', methods=['POST'])
def register_user():
    """
    Registrar nuevo usuario con foto facial
    Requiere: nombre, email, foto (base64)
    """
    try:
        data = request.json
        name = data.get('name')
        email = data.get('email')
        photo_base64 = data.get('photo')
        
        if not all([name, email, photo_base64]):
            return jsonify({'error': 'Faltan datos requeridos'}), 400
        
        # Registrar usuario
        user_id = face_system.register_user(name, email, photo_base64)
        
        return jsonify({
            'success': True,
            'message': 'Usuario registrado exitosamente',
            'user_id': user_id,
            'timestamp': datetime.now().isoformat()
        }), 201
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/verify', methods=['POST'])
def verify_user():
    """
    Verificar identidad del usuario mediante foto facial
    Requiere: foto (base64)
    """
    try:
        data = request.json
        photo_base64 = data.get('photo')
        
        if not photo_base64:
            return jsonify({'error': 'Se requiere una foto'}), 400
        
        # Verificar usuario
        result = face_system.verify_user(photo_base64)
        
        return jsonify({
            'success': result['match_found'],
            'user_id': result.get('user_id'),
            'confidence': result.get('confidence'),
            'message': result['message'],
            'timestamp': datetime.now().isoformat()
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/users', methods=['GET'])
def get_users():
    """
    Obtener lista de usuarios registrados (Admin)
    """
    try:
        users = face_system.get_all_users()
        return jsonify({
            'success': True,
            'users': users,
            'total': len(users)
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/user/<user_id>', methods=['GET'])
def get_user(user_id):
    """
    Obtener información de un usuario específico
    """
    try:
        user = face_system.get_user(user_id)
        if user:
            return jsonify({'success': True, 'user': user}), 200
        return jsonify({'error': 'Usuario no encontrado'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/reports', methods=['GET'])
def get_reports():
    """
    Obtener reportes de verificaciones (Admin)
    """
    try:
        reports = face_system.get_reports()
        return jsonify({
            'success': True,
            'reports': reports,
            'total': len(reports)
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/statistics', methods=['GET'])
def get_statistics():
    """
    Obtener estadísticas del sistema
    """
    try:
        stats = face_system.get_statistics()
        return jsonify({
            'success': True,
            'statistics': stats
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Ruta no encontrada'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Error interno del servidor'}), 500

# ==================== MAIN ====================

if __name__ == '__main__':
    print("🔐 FaceAuth API iniciada...")
    print("📍 Servidor: http://localhost:5000")
    print("📚 Documentación: http://localhost:5000/api/docs")
    app.run(debug=True, host='0.0.0.0', port=5000)