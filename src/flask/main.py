from flask import Flask, request
app = Flask(__name__)

# 動作確認
@app.route('/', methods=['GET'])
def index():
    return '<h1>Hello, Flask (Env2)</h1>'

# 課題1-1: /list
@app.route('/list', methods=['GET'])
def list_fruits():
    return '''<ul>
<li>りんご</li>
<li>みかん</li>
<li>メロン</li>
</ul>'''

# 課題1-2: /fruits/<name>
@app.route('/fruits/<string:name>', methods=['GET'])
def fruits_detail(name: str):
    mapping = {'apple': 'りんご', 'orange': 'みかん'}
    return f"<p>{mapping.get(name.lower(), '該当なし')}</p>"

# 課題1-3: /detail?id=1234
@app.route('/detail', methods=['GET'])
def detail():
    id_value = request.args.get('id')  # 例: /detail?id=1234&method=foo
    if id_value is None or not id_value.isdigit():
        return '<p>id が指定されていません</p>', 400
    return f'<p>your request id is {id_value}</p>'

# 課題1-4: フォーム → POST 受信
@app.route('/post1', methods=['GET'])
def post1_form():
    return '''<form action="/post2" method="post">
  <input type="text" name="testvalue" />
  <input type="submit" value="submit" />
</form>'''

@app.route('/post2', methods=['POST'])
def post2_receive():
    msg = request.form.get('testvalue', '')
    return f'<p>your message is {msg}</p>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
