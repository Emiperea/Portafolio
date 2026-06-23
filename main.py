from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuración de la base de datos
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///portfolio.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Tabla para guardar los mensajes de contacto
class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    email = db.Column(db.String(100), nullable=False)
    text = db.Column(db.Text, nullable=False)


# Página principal
@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')


# Procesar botones de habilidades
@app.route('/', methods=['POST'])
def process_form():

    # Si el formulario enviado es el de contacto
    if 'email' in request.form and 'text' in request.form:

        email = request.form['email']
        text = request.form['text']

        contact = Contact(
            email=email,
            text=text
        )

        db.session.add(contact)
        db.session.commit()

        return redirect('/')

    # Si el formulario enviado es el de habilidades
    button_python = request.form.get('button_python')
    button_discord = request.form.get('button_discord')
    button_html = request.form.get('button_html')
    button_db = request.form.get('button_db')

    return render_template(
        'index.html',
        button_python=button_python,
        button_discord=button_discord,
        button_html=button_html,
        button_db=button_db
    )


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)