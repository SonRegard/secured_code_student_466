from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route('/search')
def search():
    q=request.args.get('q','')
    return render_template_string('<html><body>Results for: %s</body></html>'%q)
