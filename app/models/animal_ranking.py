from datetime import datetime

from ..extensions import db


class AnimalRanking(db.Model):
    """Stores animal performance rankings and comparisons."""

    __tablename__ = 'animal_rankings'

    id = db.Column(db.Integer, primary_key=True)
    cow_id = db.Column(db.Integer, db.ForeignKey('cows.id'), nullable=False, index=True)
    ranking_type = db.Column(db.String(100), nullable=False, index=True)
    ranking_period = db.Column(db.String(50), nullable=False)
    period_start = db.Column(db.Date, nullable=False)
    period_end = db.Column(db.Date, nullable=False)
    rank = db.Column(db.Integer, nullable=False)
    total_animals = db.Column(db.Integer, nullable=False)
    score = db.Column(db.Float, nullable=False)
    percentile = db.Column(db.Float, nullable=True)
    comparison_data = db.Column(db.JSON, nullable=True)
    herd_id = db.Column(db.Integer, nullable=True, index=True)
    breed = db.Column(db.String(100), nullable=True)

    cow = db.relationship('Cow', backref='animal_rankings')

    def __repr__(self):
        return f'<AnimalRanking id={self.id} cow_id={self.cow_id} type={self.ranking_type} rank={self.rank}/{self.total_animals}>'
