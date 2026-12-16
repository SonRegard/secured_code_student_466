from flask import Flask, request, jsonify

app = Flask(__name__)
USERS = {'1': {'name': 'alice', 'data': 'secret1'},
         '2': {'name': 'bob', 'data': 'secret2'}}
ADMINS = {'99'}  # роли: админът чете всичко


@app.route('/user/<uid>/data')
def get_data(uid):
    # учебно опростяване: хедърът се приема за доказана самоличност
    auth = request.headers.get('X-User-ID')
    if not auth:
        return jsonify({'error': 'not authenticated'}), 401
    if auth != uid and auth not in ADMINS:
        return jsonify({'error': 'forbidden'}), 403
    if uid not in USERS:
        return jsonify({'error': 'not found'}), 404
    return jsonify({'data': USERS[uid]['data']})
