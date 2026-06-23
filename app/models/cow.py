from datetime import date
from ..extensions import db


class Cow(db.Model):
    """Core animal profile for herd management."""

    __tablename__ = 'cows'

    id = db.Column(db.Integer, primary_key=True)
    animal_id = db.Column(db.String(100), unique=True, nullable=False, index=True)
    rfid_number = db.Column(db.String(100), unique=True, nullable=True)
    qr_code = db.Column(db.String(100), unique=True, nullable=True)
    ear_tag_number = db.Column(db.String(100), unique=True, nullable=True)
    electronic_collar_id = db.Column(db.String(100), unique=True, nullable=True)
    breed_id = db.Column(db.Integer, db.ForeignKey('breeds.id'), nullable=True)
    gender = db.Column(db.String(20), nullable=False)
    date_of_birth = db.Column(db.Date, nullable=True)
    purchase_date = db.Column(db.Date, nullable=True)
    source_farm = db.Column(db.String(255), nullable=True)
    ownership_details = db.Column(db.String(255), nullable=True)
    location = db.Column(db.String(255), nullable=True)
    active = db.Column(db.Boolean, default=True, nullable=False)

    breed = db.relationship('Breed', backref='cows')

    def age(self):
        if not self.date_of_birth:
            return None
        today = date.today()
        return today.year - self.date_of_birth.year - ((today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day))
