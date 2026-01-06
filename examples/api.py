"""
API REST simple avec Flask
Démontre la création d'une API web basique
"""

from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

# Base de données simulée
tasks = [
    {'id': 1, 'title': 'Apprendre Python', 'completed': False},
    {'id': 2, 'title': 'Essayer Claude Code', 'completed': True},
]


@app.route('/api/health', methods=['GET'])
def health_check():
    """Vérifie que l'API fonctionne"""
    return jsonify({
        'status': 'ok',
        'timestamp': datetime.now().isoformat()
    })


@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """Récupère toutes les tâches"""
    return jsonify({'tasks': tasks})


@app.route('/api/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Récupère une tâche spécifique"""
    task = next((t for t in tasks if t['id'] == task_id), None)
    if task is None:
        return jsonify({'error': 'Task not found'}), 404
    return jsonify(task)


@app.route('/api/tasks', methods=['POST'])
def create_task():
    """Crée une nouvelle tâche"""
    data = request.get_json()

    if not data or 'title' not in data:
        return jsonify({'error': 'Title is required'}), 400

    new_task = {
        'id': max(t['id'] for t in tasks) + 1 if tasks else 1,
        'title': data['title'],
        'completed': data.get('completed', False)
    }

    tasks.append(new_task)
    return jsonify(new_task), 201


@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """Met à jour une tâche existante"""
    task = next((t for t in tasks if t['id'] == task_id), None)
    if task is None:
        return jsonify({'error': 'Task not found'}), 404

    data = request.get_json()
    task['title'] = data.get('title', task['title'])
    task['completed'] = data.get('completed', task['completed'])

    return jsonify(task)


@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Supprime une tâche"""
    global tasks
    task = next((t for t in tasks if t['id'] == task_id), None)
    if task is None:
        return jsonify({'error': 'Task not found'}), 404

    tasks = [t for t in tasks if t['id'] != task_id]
    return '', 204


if __name__ == '__main__':
    print("API démarrée sur http://localhost:5000")
    print("Endpoints disponibles:")
    print("  GET    /api/health")
    print("  GET    /api/tasks")
    print("  GET    /api/tasks/<id>")
    print("  POST   /api/tasks")
    print("  PUT    /api/tasks/<id>")
    print("  DELETE /api/tasks/<id>")
    app.run(debug=True)
