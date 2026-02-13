
from . import db
from datetime import date

class Entry(db.Model):
    __tablename__ = 'entries'
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False, unique=True)
    colour = db.Column(db.String(32), nullable=False)
    sleep = db.Column(db.String(8), nullable=False)
    consistency = db.Column(db.String(256), nullable=True)
    productivity = db.Column(db.String(256), nullable=True)
    anticipatory = db.Column(db.String(256), nullable=True)

    def __repr__(self):
        return f"<Entry {self.id} | {self.date}>"
