from blueprintapp import db

class Paciente(db.Model):
    __tablename__ = "pacientes"
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False)
    telefono = db.Column(db.String, nullable=False)

    citas = db.relationship('Cita', backref='paciente', lazy=True)

    def __repr__(self):
        return f"<PACIENTE: {self.nombre} - {self.telefono}>"