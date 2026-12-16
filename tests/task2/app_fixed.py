from flask import Flask, request, render_template

app = Flask(__name__)  # търси templates/ до този файл


@app.route('/search')
def search():
    q = request.args.get('q', '')
    return render_template('search.html', q=q)  # auto-escaping


@app.after_request
def security_headers(resp):
    resp.headers['Content-Security-Policy'] = "default-src 'self'"
    resp.headers['X-Content-Type-Options'] = 'nosniff'
    resp.headers['X-XSS-Protection'] = '0'  # legacy филтърът се изключва
    return resp


if __name__ == '__main__':
    app.run()
