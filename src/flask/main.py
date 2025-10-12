from flask import Flask, request, render_template
app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    return '<h1>Hello, Flask (Env2)</h1>'

@app.route('/list', methods=['GET'])
def show_list():
    return """<ul>
<li>りんご</li>
<li>みかん</li>
<li>メロン</li>
</ul>"""

@app.route('/fruits/<string:name>', methods=['GET'])
def fruits_detail(name: str):
    if name == 'apple':
        return 'りんご'
    elif name == 'orange':
        return 'みかん'
    else:
        return '該当なし', 200

@app.route('/detail', methods=['GET'])
def detail():
    rid = request.args.get('id', '')
    return f"<p>your request id is {rid}</p>"

@app.route('/post1', methods=['GET'])
def post1_form():
    return """
<form action="/post2" method="post">
  <input type="text" name="testvalue" />
  <input type="submit" value="submit" />
</form>
"""

@app.route('/post2', methods=['POST'])
def post2_receive():
    val = request.form.get('testvalue', '')
    return f"<p>your message is {val}</p>"

# ★ ここを app.run より上に置く！
@app.route('/template_sample', methods=['GET'])
def template_sample():
    return render_template('page.html', message='MESSAGE')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
