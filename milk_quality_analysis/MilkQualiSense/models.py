from database import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(128), unique=True, nullable=False)
    email = db.Column(db.String(128), unique=True, nullable=False)
    password = db.Column(db.String(128), nullable=False)

    def __repr__(self) -> str:
        return f'<User {self.username}>'

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email
        }

class PredictionLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True) # Valid to be anonymous
    ph = db.Column(db.Float, nullable=False)
    temperature = db.Column(db.Float, nullable=False)
    taste = db.Column(db.Integer, nullable=False)
    odor = db.Column(db.Integer, nullable=False)
    fat = db.Column(db.Float, nullable=False)
    turbidity = db.Column(db.Integer, nullable=False)
    colour = db.Column(db.Integer, nullable=False)
    grade = db.Column(db.String(20), nullable=False) # High, Medium, Low
    adulteration_pred = db.Column(db.String(50), nullable=True) # Pure, Water, etc.
    timestamp = db.Column(db.DateTime, server_default=db.func.now())
