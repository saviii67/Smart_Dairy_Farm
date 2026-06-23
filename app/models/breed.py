from ..extensions import db


class Breed(db.Model):
    """Breed library for indigenous, exotic, and crossbreed classifications."""

    __tablename__ = 'breeds'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    description = db.Column(db.String(255), nullable=True)

    def __repr__(self):
        return f'<Breed {self.name}>'
