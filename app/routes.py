from flask import Blueprint, request, jsonify
from .models import Producto
from . import db

api_bp = Blueprint('api', __name__)


#GET ALL PRODUCTOS
@api_bp.route('/productos', methods=['GET'])
def get_productos():
    productos = Producto.query.all()
    return jsonify([p.to_dict() for p in productos]), 200

#GET PRODUCTOS POR ID
@api_bp.route('/productos/<int:id>', methods=['GET'])
def get_producto(id):
    producto = Producto.query.get_or_404(id)
    return jsonify(producto.to_dict()), 200

#CREATE PRODUCTO
@api_bp.route('/productos', methods=['POST'])
def create_producto():
    data = request.get_json()
    try:
        nuevo = Producto(
            categoria_id=data['categoria_id'],
            nombre=data['nombre'],
            descripcion=data['descripcion'],
            precio=float(data['precio']),
            imagen=data['imagen']
        )
        db.session.add(nuevo)
        db.session.commit()
        return jsonify(nuevo.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

#UPDATE PRODUCTO
@api_bp.route('/productos/<int:id>', methods=['PUT'])
def update_producto(id):
    producto = Producto.query.get_or_404(id)
    data = request.get_json()
    try:
        if 'categoria_id' in data: producto.categoria_id = data['categoria_id']
        if 'nombre' in data: producto.nombre = data['nombre']
        if 'descripcion' in data: producto.descripcion = data['descripcion']
        if 'precio' in data: producto.precio = float(data['precio'])
        if 'imagen' in data: producto.imagen = data['imagen']

        db.session.commit()
        return jsonify(producto.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

#DELETE PRODUCTO
@api_bp.route('/productos/<int:id>', methods=['DELETE'])
def delete_producto(id):
    producto = Producto.query.get_or_404(id)
    try:
        db.session.delete(producto)
        db.session.commit()
        return jsonify({'message': 'Eliminado correctamente'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500