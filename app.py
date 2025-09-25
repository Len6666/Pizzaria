from flask import Flask, request, render_template, redirect
from flask_sqlalchemy import SQLAlchemy
from app import db


app = Flask(__name__)

db = SQLAlchemy(app)


class Cliente(db.Model):
    id = db.Column(db.Number(50), primary_key=True)
    nome = db.Column(db.String(50), nulllable=False)
    email = db.Column(db.String(50), unique=True)
    pedido = db.relationship('Pedidos', backref='pedidos', lazy=True)

   
    def __repr__(self):
        return f'<Cliente {self.nome}>'
    

class Pizza(db.Model):
    id = db.Column(db.Number(50), primary_key=True)
    sabor = db.Column(db.String(50), nulllable=False)
    preco = db.Column(db.Number(50), nulllable=False)
    pedido = db.relationship('Pedidos', backref='pedidos', lazy=True)


    def __repr__(self):
        return f'<Pizza {self.sabor}>'
    
@app.route('/')
def listar():
    pizzas = Pizza.query.all()
    return render_template('lista.html', pizzas=pizzas)


@app.route('/')
def listar():
    clientes = Cliente.query.all()
    return render_template('lista.html', clientes=clientes)


@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    nome = request.form.get('nome')
    email = request.form.get('email')
    sabor = request.form.get('sabor')
    preco = request.form.get('preco')

    novo_cliente = Cliente(nome=nome, email=email)
    db.session.add(novo_cliente)
    db.session.commit()

    nova_pizza = Pizza(sabor=sabor, preco=preco)
    db.session.add(nova_pizza)
    db.session.commit()

    return redirect('/')
3
if __name__ == '__main__':
    #Criando banco de dados
    with app.app_context():
        db.create_all()
    app.run(debug=True)