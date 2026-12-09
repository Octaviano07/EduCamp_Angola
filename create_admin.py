from getpass import getpass
from app import create_app
from app.extensions import db
from app.models import Admin

app = create_app()

with app.app_context():
    db.create_all()
    username = input('Utilizador: ').strip()
    password = getpass('Palavra-passe: ')

    if Admin.query.filter_by(username=username).first():
        print('Esse utilizador já existe.')
    else:
        admin = Admin(username=username)
        admin.set_password(password)
        db.session.add(admin)
        db.session.commit()
        print('Admin criado.')