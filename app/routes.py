from flask import Blueprint, jsonify, request
from .models import Tarea
from . import db

main = Blueprint('main', __name__)

@main.route('/')
def home():
    return jsonify({"message": "SmartTasks API estructurada funcionando"})

@main.route('/tareas', methods=['GET'])
def obtener_tareas():
    tareas = Tarea.query.all()
    return jsonify([{"id": t.id, "titulo": t.titulo, "estado": t.estado} for t in tareas])

@main.route('/tareas', methods=['POST'])
def crear_tarea():
    data = request.json
    nueva_tarea = Tarea(titulo=data["titulo"], estado=data["estado"])
    db.session.add(nueva_tarea)
    db.session.commit()
    return jsonify({"message": "Tarea creada", "id": nueva_tarea.id}), 201

@main.route('/tareas/<int:tarea_id>', methods=['PUT'])
def actualizar_tarea(tarea_id):
    data = request.json
    tarea = Tarea.query.get(tarea_id)
    if tarea:
        tarea.titulo = data.get("titulo", tarea.titulo)
        tarea.estado = data.get("estado", tarea.estado)
        db.session.commit()
        return jsonify({"message": "Tarea actualizada"})
    return jsonify({"error": "Tarea no encontrada"}), 404

@main.route('/tareas/<int:tarea_id>', methods=['DELETE'])
def borrar_tarea(tarea_id):
    tarea = Tarea.query.get(tarea_id)
    if tarea:
        db.session.delete(tarea)
        db.session.commit()
        return jsonify({"message": "Tarea eliminada"})
    return jsonify({"error": "Tarea no encontrada"}), 404
