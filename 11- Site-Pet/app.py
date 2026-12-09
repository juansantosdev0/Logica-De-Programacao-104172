from datetime import datetime
from flask import Flask, render_template


app = Flask(__name__)

@app.context_processor
def atualizar_data():
    return {'anoAtual': datetime.now().year}


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/produtos')
def produtos():
    return render_template('produtos.html')

@app.route('/servicos')
def servico():
    return render_template('servico.html')

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')



if __name__ == '__main__':
    app.run(debug=True)