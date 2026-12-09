from app.extensions import db


class Campus(db.Model):
    __tablename__ = 'campuses'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    municipality = db.Column(db.String(100))
    neighborhood = db.Column(db.String(100))
    address = db.Column(db.String(255))
    landmark = db.Column(db.String(255))
    phone = db.Column(db.String(50))

    institution_id = db.Column(
        db.Integer, db.ForeignKey('institutions.id'), nullable=False
    )
    province_id = db.Column(
        db.Integer, db.ForeignKey('provinces.id'), nullable=False
    )

    institution = db.relationship(
    'Institution',
    backref=db.backref('campuses', lazy=True,
                       cascade='all, delete-orphan'),
)
    province = db.relationship(
        'Province', backref=db.backref('campuses', lazy=True)
    )

    def __repr__(self):
        return f'<Campus {self.name}>'