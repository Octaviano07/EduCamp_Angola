from app.extensions import db


class Institution(db.Model):
    __tablename__ = 'institutions'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), unique=True, nullable=False)
    institution_type = db.Column(db.String(50), nullable=False)
    is_public = db.Column(db.Boolean, nullable=False)
    description = db.Column(db.Text)
    logo_url = db.Column(db.String(255))
    website = db.Column(db.String(255))
    facebook = db.Column(db.String(255))
    instagram = db.Column(db.String(255))
    last_verified = db.Column(db.Date)

    def __repr__(self):
        return f'<Institution {self.name}>'