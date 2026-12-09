from datetime import datetime, timezone
from app.extensions import db


class Suggestion(db.Model):
    __tablename__ = 'suggestions'

    id = db.Column(db.Integer, primary_key=True)
    institution_name = db.Column(db.String(150), nullable=False)
    contact = db.Column(db.String(255))
    comment = db.Column(db.Text)
    status = db.Column(db.String(20), nullable=False, default='pending')
    created_at = db.Column(
        db.DateTime, default=lambda: datetime.now(timezone.utc)
    )

    province_id = db.Column(
        db.Integer, db.ForeignKey('provinces.id'), nullable=False
    )
    province = db.relationship('Province')

    def __repr__(self):
        return f'<Suggestion {self.institution_name} [{self.status}]>'