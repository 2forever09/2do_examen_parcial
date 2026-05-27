from flask import request, render_template, redirect, url_for, Blueprint

from blueprintapp import db
from blueprintapp.citas.models import Cita
from blueprintapp.medicos.models import Medico
from blueprintapp.pacientes.models import Paciente

from datetime import datetime

bp_citas = Blueprint(
    'bp_citas',
    __name__,
    template_folder='templates'
)

# LISTAR
@bp_citas.route("/")
def index():

    citas = Cita.query.all()

    return render_template(
        'citas/index.html',
        citas=citas
    )

# CREAR
@bp_citas.route("/create", methods=['GET', 'POST'])
def create():

    medicos = Medico.query.all()
    pacientes = Paciente.query.all()

    if request.method == 'GET':

        return render_template(
            'citas/create.html',
            medicos=medicos,
            pacientes=pacientes
        )

    elif request.method == 'POST':

        fecha = datetime.strptime(request.form.get('fecha'), "%Y-%m-%d").date()

        # ✅ FIX SOLO AQUÍ
        hora_raw = request.form.get('hora')
        hora = datetime.strptime(hora_raw[:5], "%H:%M").time()

        cita = Cita(
            fecha=fecha,
            hora=hora,
            medico_id=request.form.get('medico_id'),
            paciente_id=request.form.get('paciente_id')
        )

        db.session.add(cita)
        db.session.commit()

        return redirect(url_for('bp_citas.index'))

# EDITAR
@bp_citas.route("/edit/<int:id>", methods=['GET', 'POST'])
def edit(id):

    cita = Cita.query.get_or_404(id)
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()

    if request.method == 'GET':

        return render_template(
            'citas/edit.html',
            cita=cita,
            medicos=medicos,
            pacientes=pacientes
        )

    elif request.method == 'POST':

        cita.fecha = datetime.strptime(request.form.get('fecha'), "%Y-%m-%d").date()

        # ✅ FIX SOLO AQUÍ
        hora_raw = request.form.get('hora')
        hora = datetime.strptime(hora_raw[:5], "%H:%M").time()

        cita.medico_id = request.form.get('medico_id')
        cita.paciente_id = request.form.get('paciente_id')

        db.session.commit()

        return redirect(url_for('bp_citas.index'))

# ELIMINAR
@bp_citas.route("/delete/<int:id>")
def delete(id):

    cita = Cita.query.get_or_404(id)

    db.session.delete(cita)
    db.session.commit()

    return redirect(url_for('bp_citas.index'))