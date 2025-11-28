from flask import request, jsonify, abort
from flask_restful import Resource
from db_setup import db
from models import Juego
from . import api

# -------------------------------
#  Recurso: Lista de juegos
# -------------------------------
class JuegoList(Resource):
    def get(self):
        """Devuelve todos los juegos (GET /api/juegos)."""
        juegos = Juego.query.all()
        data = [
            {
                "id": j.id,
                "nombre": j.nombre,
                "descripcion": j.descripcion,
                "precio": float(j.precio)
            }
            for j in juegos
        ]
        return jsonify(data)

    def post(self):
        """Crea un nuevo juego (POST /api/juegos)."""
        if not request.json:
            abort(400, description="Solicitud inválida: falta cuerpo JSON")

        nombre = request.json.get("nombre")
        descripcion = request.json.get("descripcion")
        precio = request.json.get("precio")

        if not nombre or not descripcion or precio is None:
            abort(400, description="Campos requeridos: nombre, descripcion, precio")

        nuevo = Juego(nombre=nombre, descripcion=descripcion, precio=precio)
        db.session.add(nuevo)
        db.session.commit()

        return jsonify({
            "mensaje": "Juego creado correctamente",
            "juego": {
                "id": nuevo.id,
                "nombre": nuevo.nombre,
                "descripcion": nuevo.descripcion,
                "precio": float(nuevo.precio)
            }
        }), 201


# -------------------------------
#  Recurso: Juego individual
# -------------------------------
class JuegoResource(Resource):
    def get(self, id):
        """Devuelve un juego por su ID (GET /api/juegos/<id>)."""
        juego = Juego.query.get(id)
        if not juego:
            abort(404, description="Juego no encontrado")
        return jsonify({
            "id": juego.id,
            "nombre": juego.nombre,
            "descripcion": juego.descripcion,
            "precio": float(juego.precio)
        })

    def put(self, id):
        """Actualiza un juego existente (PUT /api/juegos/<id>)."""
        juego = Juego.query.get(id)
        if not juego:
            abort(404, description="Juego no encontrado")

        data = request.get_json()
        if not data:
            abort(400, description="Solicitud inválida")

        juego.nombre = data.get("nombre", juego.nombre)
        juego.descripcion = data.get("descripcion", juego.descripcion)
        juego.precio = data.get("precio", juego.precio)

        db.session.commit()
        return jsonify({
            "mensaje": "Juego actualizado correctamente",
            "juego": {
                "id": juego.id,
                "nombre": juego.nombre,
                "descripcion": juego.descripcion,
                "precio": float(juego.precio)
            }
        })

    def delete(self, id):
        """Elimina un juego (DELETE /api/juegos/<id>)."""
        juego = Juego.query.get(id)
        if not juego:
            abort(404, description="Juego no encontrado")

        db.session.delete(juego)
        db.session.commit()
        return '', 204  # No Content


# Registrar recursos en la API
api.add_resource(JuegoList, '/juegos')
api.add_resource(JuegoResource, '/juegos/<int:id>')
