import face_recognition
import numpy as np
import cv2
import base64
import json
import os
from io import BytesIO
from PIL import Image
from datetime import datetime
import uuid

class FaceRecognitionSystem:
    """
    Sistema de reconocimiento facial para autenticación biométrica
    """
    
    def __init__(self):
        self.users_db = 'users_database.json'
        self.reports_db = 'reports_database.json'
        self.known_face_encodings = []
        self.known_face_names = []
        self.known_face_ids = []
        self.load_data()
    
    def load_data(self):
        """Cargar datos de usuarios y reportes desde archivos"""
        if os.path.exists(self.users_db):
            with open(self.users_db, 'r') as f:
                self.users_data = json.load(f)
        else:
            self.users_data = {}
        
        if os.path.exists(self.reports_db):
            with open(self.reports_db, 'r') as f:
                self.reports_data = json.load(f)
        else:
            self.reports_data = []
        
        # Cargar encodings de usuarios registrados
        self.reload_encodings()
    
    def save_data(self):
        """Guardar datos de usuarios y reportes"""
        with open(self.users_db, 'w') as f:
            json.dump(self.users_data, f, indent=4)
        
        with open(self.reports_db, 'w') as f:
            json.dump(self.reports_data, f, indent=4)
    
    def reload_encodings(self):
        """Recargar encodings de rostros de la base de datos"""
        self.known_face_encodings = []
        self.known_face_names = []
        self.known_face_ids = []
        
        for user_id, user_data in self.users_data.items():
            if 'face_encoding' in user_data:
                encoding = np.array(user_data['face_encoding'])
                self.known_face_encodings.append(encoding)
                self.known_face_names.append(user_data['name'])
                self.known_face_ids.append(user_id)
    
    def photo_base64_to_image(self, photo_base64):
        """Convertir foto en base64 a imagen OpenCV"""
        try:
            # Remover prefijo data:image si existe
            if ',' in photo_base64:
                photo_base64 = photo_base64.split(',')[1]
            
            # Decodificar base64
            image_data = base64.b64decode(photo_base64)
            image = Image.open(BytesIO(image_data))
            
            # Convertir a numpy array
            image_array = np.array(image)
            
            # Convertir RGB a BGR para OpenCV
            if len(image_array.shape) == 3 and image_array.shape[2] == 3:
                image_array = cv2.cvtColor(image_array, cv2.COLOR_RGB2BGR)
            
            return image_array
        
        except Exception as e:
            raise Exception(f"Error al procesar imagen: {str(e)}")
    
    def extract_face_encoding(self, image_array):
        """Extraer encoding del rostro de una imagen"""
        try:
            # Detectar rostros
            face_locations = face_recognition.face_locations(image_array, model='hog')
            
            if not face_locations:
                return None, "No se detectó ningún rostro en la imagen"
            
            if len(face_locations) > 1:
                return None, "Se detectaron múltiples rostros. Por favor, asegúrate de que solo haya un rostro."
            
            # Extraer encoding del rostro
            face_encodings = face_recognition.face_encodings(image_array, face_locations)
            
            if not face_encodings:
                return None, "No se pudo extraer el encoding del rostro"
            
            return face_encodings[0], "OK"
        
        except Exception as e:
            return None, f"Error al procesar rostro: {str(e)}"
    
    def register_user(self, name, email, photo_base64):
        """Registrar nuevo usuario con foto facial"""
        try:
            # Convertir foto a imagen
            image_array = self.photo_base64_to_image(photo_base64)
            
            # Extraer encoding del rostro
            face_encoding, message = self.extract_face_encoding(image_array)
            
            if face_encoding is None:
                raise Exception(message)
            
            # Generar ID único
            user_id = str(uuid.uuid4())[:8]
            
            # Guardar usuario
            self.users_data[user_id] = {
                'id': user_id,
                'name': name,
                'email': email,
                'face_encoding': face_encoding.tolist(),
                'created_at': datetime.now().isoformat(),
                'status': 'active',
                'verification_count': 0
            }
            
            # Recargar encodings
            self.reload_encodings()
            
            # Guardar datos
            self.save_data()
            
            # Registrar en reportes
            self.reports_data.append({
                'timestamp': datetime.now().isoformat(),
                'event': 'USER_REGISTERED',
                'user_id': user_id,
                'user_name': name,
                'status': 'success'
            })
            self.save_data()
            
            return user_id
        
        except Exception as e:
            raise Exception(f"Error al registrar usuario: {str(e)}")
    
    def verify_user(self, photo_base64, tolerance=0.6):
        """Verificar identidad del usuario mediante foto facial"""
        try:
            # Convertir foto a imagen
            image_array = self.photo_base64_to_image(photo_base64)
            
            # Extraer encoding del rostro
            face_encoding, message = self.extract_face_encoding(image_array)
            
            if face_encoding is None:
                return {
                    'match_found': False,
                    'confidence': 0,
                    'message': message
                }
            
            # Si no hay usuarios registrados
            if not self.known_face_encodings:
                return {
                    'match_found': False,
                    'confidence': 0,
                    'message': 'No hay usuarios registrados en el sistema'
                }
            
            # Comparar con usuarios registrados
            face_distances = face_recognition.face_distance(
                self.known_face_encodings, 
                face_encoding
            )
            
            # Encontrar la coincidencia más cercana
            best_match_index = np.argmin(face_distances)
            best_match_distance = face_distances[best_match_index]
            
            # Convertir distancia a porcentaje de confianza (0-100)
            confidence = max(0, (1 - best_match_distance) * 100)
            
            # Verificar si la coincidencia es válida
            match_found = best_match_distance < tolerance
            
            user_id = self.known_face_ids[best_match_index] if match_found else None
            user_name = self.known_face_names[best_match_index] if match_found else 'Desconocido'
            
            # Actualizar estadísticas
            if match_found and user_id in self.users_data:
                self.users_data[user_id]['verification_count'] += 1
                self.save_data()
            
            # Registrar en reportes
            self.reports_data.append({
                'timestamp': datetime.now().isoformat(),
                'event': 'VERIFICATION_ATTEMPT',
                'user_id': user_id,
                'user_name': user_name,
                'confidence': round(confidence, 2),
                'status': 'verified' if match_found else 'rejected'
            })
            self.save_data()
            
            return {
                'match_found': match_found,
                'user_id': user_id,
                'user_name': user_name,
                'confidence': round(confidence, 2),
                'message': f'Identidad verificada con {confidence:.1f}% de confianza' if match_found else 'Identidad no reconocida'
            }
        
        except Exception as e:
            return {
                'match_found': False,
                'confidence': 0,
                'message': f"Error en verificación: {str(e)}"
            }
    
    def get_all_users(self):
        """Obtener lista de todos los usuarios"""
        users = []
        for user_id, user_data in self.users_data.items():
            users.append({
                'id': user_data['id'],
                'name': user_data['name'],
                'email': user_data['email'],
                'status': user_data['status'],
                'verification_count': user_data['verification_count'],
                'created_at': user_data['created_at']
            })
        return users
    
    def get_user(self, user_id):
        """Obtener información de un usuario específico"""
        if user_id in self.users_data:
            user_data = self.users_data[user_id]
            return {
                'id': user_data['id'],
                'name': user_data['name'],
                'email': user_data['email'],
                'status': user_data['status'],
                'verification_count': user_data['verification_count'],
                'created_at': user_data['created_at']
            }
        return None
    
    def get_reports(self):
        """Obtener reportes de verificaciones"""
        return sorted(self.reports_data, key=lambda x: x['timestamp'], reverse=True)
    
    def get_statistics(self):
        """Obtener estadísticas del sistema"""
        total_users = len(self.users_data)
        total_verifications = sum(report['event'] == 'VERIFICATION_ATTEMPT' for report in self.reports_data)
        successful_verifications = sum(1 for report in self.reports_data 
                                       if report['event'] == 'VERIFICATION_ATTEMPT' and report['status'] == 'verified')
        failed_verifications = total_verifications - successful_verifications
        
        success_rate = (successful_verifications / total_verifications * 100) if total_verifications > 0 else 0
        
        return {
            'total_users': total_users,
            'total_verifications': total_verifications,
            'successful_verifications': successful_verifications,
            'failed_verifications': failed_verifications,
            'success_rate': round(success_rate, 2),
            'timestamp': datetime.now().isoformat()
        }