from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tareas.db'
db = SQLAlchemy(app)

# Modelo de la base de datos
class Tarea(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    estado = db.Column(db.String(20), nullable=False)

# Crear la base de datos y tablas
with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return jsonify({"message": "SmartTasks API con base de datos funcionando"})

@app.route('/tareas', methods=['GET'])
def obtener_tareas():
    tareas = Tarea.query.all()
    return jsonify([{"id": t.id, "titulo": t.titulo, "estado": t.estado} for t in tareas])

@app.route('/tareas', methods=['POST'])
def crear_tarea():
    data = request.json
    nueva_tarea = Tarea(titulo=data["titulo"], estado=data["estado"])
    db.session.add(nueva_tarea)
    db.session.commit()
    return jsonify({"message": "Tarea creada", "id": nueva_tarea.id}), 201

@app.route('/tareas/<int:tarea_id>', methods=['PUT'])
def actualizar_tarea(tarea_id):
    data = request.json
    tarea = Tarea.query.get(tarea_id)
    if tarea:
        tarea.titulo = data.get("titulo", tarea.titulo)
        tarea.estado = data.get("estado", tarea.estado)
        db.session.commit()
        return jsonify({"message": "Tarea actualizada"})
    return jsonify({"error": "Tarea no encontrada"}), 404

@app.route('/tareas/<int:tarea_id>', methods=['DELETE'])
def borrar_tarea(tarea_id):
    tarea = Tarea.query.get(tarea_id)
    if tarea:
        db.session.delete(tarea)
        db.session.commit()
        return jsonify({"message": "Tarea eliminada"})
    return jsonify({"error": "Tarea no encontrada"}), 404

if __name__ == '__main__':
    app.run(debug=True)
