from app.extensions import db


class Offering(db.Model):
    __tablename__ = 'offerings'

    id = db.Column(db.Integer, primary_key=True)
    duration_months = db.Column(db.Integer)

    campus_id = db.Column(
        db.Integer, db.ForeignKey('campuses.id'), nullable=False
    )
    course_id = db.Column(
        db.Integer, db.ForeignKey('courses.id'), nullable=False
    )

    campus = db.relationship(
    'Campus',
    backref=db.backref('offerings', lazy=True,
                       cascade='all, delete-orphan'),
)
    course = db.relationship(
    'Course',
    backref=db.backref('offerings', lazy=True,
                       cascade='all, delete-orphan'),
)

    __table_args__ = (
        db.UniqueConstraint('campus_id', 'course_id', name='uq_campus_course'),
    )

    def __repr__(self):
        return f'<Offering campus={self.campus_id} course={self.course_id}>'