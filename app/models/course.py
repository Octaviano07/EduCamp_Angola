from app.extensions import db


class Course(db.Model):
    __tablename__ = 'courses'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    level = db.Column(db.String(30), nullable=False)
    area = db.Column(db.String(80))

    __table_args__ = (
        db.UniqueConstraint('name', 'level', name='uq_course_name_level'),
    )

    def __repr__(self):
        return f'<Course {self.name} ({self.level})>'