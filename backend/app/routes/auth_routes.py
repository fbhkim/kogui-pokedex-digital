from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app.models.user import User
from app.models import db

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    """Endpoint de login"""
    try:
        data = request.get_json()
        login = data.get('login')
        password = data.get('password')
        
        if not login or not password:
            return jsonify({'message': 'Login e senha são obrigatórios'}), 400
        
        user = User.query.filter_by(login=login).first()
        
        if user and user.check_password(password):
            access_token = create_access_token(identity=user.id_usuario)
            return jsonify({
                'access_token': access_token,
                'user': user.to_dict()
            }), 200
        
        return jsonify({'message': 'Credenciais inválidas'}), 401
        
    except Exception as e:
        return jsonify({'message': f'Erro interno: {str(e)}'}), 500

@auth_bp.route('/register', methods=['POST'])
def register():
    """Endpoint de registro"""
    try:
        data = request.get_json()
        
       
        required_fields = ['nome', 'login', 'email', 'senha']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'message': f'{field} é obrigatório'}), 400
        
        
        if User.query.filter_by(login=data['login']).first():
            return jsonify({'message': 'Login já existe'}), 400
        
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'message': 'Email já existe'}), 400
        
        
        user = User(
            nome=data['nome'],
            login=data['login'],
            email=data['email']
        )
        user.set_password(data['senha'])
        
        db.session.add(user)
        db.session.commit()
        
        return jsonify({'message': 'Usuário criado com sucesso'}), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Erro interno: {str(e)}'}), 500

@auth_bp.route('/reset-password', methods=['POST'])
@jwt_required()
def reset_password():
    """Endpoint para reset de senha"""
    try:
        current_user_id = get_jwt_identity()
        data = request.get_json()
        
        new_password = data.get('new_password')
        if not new_password:
            return jsonify({'message': 'Nova senha é obrigatória'}), 400
        
        user = User.query.get(current_user_id)
        if not user:
            return jsonify({'message': 'Usuário não encontrado'}), 404
        
        user.set_password(new_password)
        db.session.commit()
        
        return jsonify({'message': 'Senha alterada com sucesso'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Erro interno: {str(e)}'}), 500