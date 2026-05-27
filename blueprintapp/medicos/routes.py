from flask import request, render_template, redirect, url_for, Blueprint

from blueprintapp import db
from blueprintapp.medicos.models import Medico

bp_medicos = Blueprint(
    'bp_medicos',
    __name__,
    template_folder='templates'
)

@bp_medicos.route("/")
def index():

    medicos = Medico.query.all()

    return render_template(
        'medicos/index.html',
        medicos=medicos
    )

@bp_medicos.route("/create", methods=['GET', 'POST'])
def create():

    if request.method == 'GET':

        return render_template('medicos/create.html')

    elif request.method == 'POST':

        nombre = request.form.get('nombre')
        especialidad = request.form.get('especialidad')

        medico = Medico(
            nombre=nombre,
            especialidad=especialidad
        )

        db.session.add(medico)
        db.session.commit()

        return redirect(url_for('bp_medicos.index'))

@bp_medicos.route("/edit/<int:id>", methods=['GET', 'POST'])
def edit(id):

    medico = Medico.query.get_or_404(id)

    if request.method == 'GET':

        return render_template(
            'medicos/edit.html',
            medico=medico
        )

    elif request.method == 'POST':

        medico.nombre = request.form.get('nombre')
        medico.especialidad = request.form.get('especialidad')

        db.session.commit()

        return redirect(url_for('bp_medicos.index'))

@bp_medicos.route("/delete/<int:id>")
def delete(id):

    medico = Medico.query.get_or_404(id)

    db.session.delete(medico)
    db.session.commit()

    return redirect(url_for('bp_medicos.index'))