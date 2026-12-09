from datetime import date
from flask import (Blueprint, render_template, request, redirect,
                   url_for, flash, abort)
from flask_login import login_user, logout_user, current_user
from sqlalchemy.exc import IntegrityError
from app.extensions import db, login_manager
from app.models import (Admin, Institution, Campus, Course, Offering,
                        Province, Suggestion)
from app.admin.forms import (LoginForm, DeleteForm, CampusForm,
                             CourseForm, OfferingForm)
from app.institutions.forms import InstitutionForm

admin_bp = Blueprint('admin', __name__)


@admin_bp.before_request
def require_login():
    if request.endpoint == 'admin.login':
        return None
    if not current_user.is_authenticated:
        return login_manager.unauthorized()


@admin_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('admin.dashboard'))

    form = LoginForm()
    if form.validate_on_submit():
        admin = Admin.query.filter_by(username=form.username.data).first()
        if admin and admin.check_password(form.password.data):
            login_user(admin)
            next_url = request.args.get('next', '')
            if next_url.startswith('/') and not next_url.startswith('//'):
                return redirect(next_url)
            return redirect(url_for('admin.dashboard'))
        flash('Utilizador ou palavra-passe incorretos.', 'danger')

    return render_template('admin/login.html', form=form)


@admin_bp.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('public.index'))


@admin_bp.route('/')
def dashboard():
    return render_template(
        'admin/dashboard.html',
        institutions_count=Institution.query.count(),
        pending_count=Suggestion.query.filter_by(status='pending').count(),
    )

@admin_bp.route('/instituicoes')
def institutions_list():
    institutions = Institution.query.order_by(Institution.name).all()
    return render_template('admin/institutions_list.html',
                           institutions=institutions, delete_form=DeleteForm())


@admin_bp.route('/instituicoes/nova', methods=['GET', 'POST'])
def institution_new():
    form = InstitutionForm(name=request.args.get('name', ''))
    if form.validate_on_submit():
        institution = Institution()
        form.populate_obj(institution)
        institution.last_verified = institution.last_verified or date.today()
        try:
            db.session.add(institution)
            db.session.commit()
            flash('Instituição criada.', 'success')
            return redirect(url_for('admin.institutions_list'))
        except IntegrityError:
            db.session.rollback()
            flash('Já existe uma instituição com esse nome.', 'danger')
    return render_template('admin/institution_form.html',
                           form=form, title='Nova instituição')


@admin_bp.route('/instituicoes/<int:institution_id>/editar',
                methods=['GET', 'POST'])
def institution_edit(institution_id):
    institution = Institution.query.get_or_404(institution_id)
    form = InstitutionForm(obj=institution)
    if form.validate_on_submit():
        form.populate_obj(institution)
        try:
            db.session.commit()
            flash('Instituição atualizada.', 'success')
            return redirect(url_for('admin.institutions_list'))
        except IntegrityError:
            db.session.rollback()
            flash('Já existe uma instituição com esse nome.', 'danger')
    return render_template('admin/institution_form.html',
                           form=form, title='Editar instituição')


@admin_bp.route('/instituicoes/<int:institution_id>/apagar', methods=['POST'])
def institution_delete(institution_id):
    form = DeleteForm()
    if form.validate_on_submit():
        institution = Institution.query.get_or_404(institution_id)
        db.session.delete(institution)
        db.session.commit()
        flash('Instituição apagada.', 'success')
    return redirect(url_for('admin.institutions_list'))

# ---------- auxiliares ----------

def commit_or_flash(ok_msg, error_msg):
    try:
        db.session.commit()
        flash(ok_msg, 'success')
        return True
    except IntegrityError:
        db.session.rollback()
        flash(error_msg, 'danger')
        return False


def delete_item(model, item_id, ok_msg, back_endpoint):
    form = DeleteForm()
    if form.validate_on_submit():
        db.session.delete(model.query.get_or_404(item_id))
        db.session.commit()
        flash(ok_msg, 'success')
    return redirect(url_for(back_endpoint))


# ---------- campus ----------

def make_campus_form(obj=None):
    form = CampusForm(obj=obj)
    form.institution_id.choices = [
        (i.id, i.name) for i in Institution.query.order_by(Institution.name)]
    form.province_id.choices = [
        (p.id, p.name) for p in Province.query.order_by(Province.name)]
    return form


@admin_bp.route('/campus')
def campus_list():
    items = (Campus.query.join(Campus.institution)
             .order_by(Institution.name, Campus.name).all())
    rows = [(c.id, f'{c.institution.name} — {c.name}', c.province.name)
            for c in items]
    return render_template(
        'admin/list.html', title='Campus', rows=rows,
        new_url=url_for('admin.campus_new'),
        edit_endpoint='admin.campus_edit',
        delete_endpoint='admin.campus_delete', delete_form=DeleteForm())


@admin_bp.route('/campus/novo', methods=['GET', 'POST'])
def campus_new():
    form = make_campus_form()
    if form.validate_on_submit():
        campus = Campus()
        form.populate_obj(campus)
        db.session.add(campus)
        if commit_or_flash('Campus criado.', 'Não foi possível guardar.'):
            return redirect(url_for('admin.campus_list'))
    return render_template('admin/form.html', form=form, title='Novo campus',
                           back_url=url_for('admin.campus_list'))


@admin_bp.route('/campus/<int:item_id>/editar', methods=['GET', 'POST'])
def campus_edit(item_id):
    campus = Campus.query.get_or_404(item_id)
    form = make_campus_form(obj=campus)
    if form.validate_on_submit():
        form.populate_obj(campus)
        if commit_or_flash('Campus atualizado.', 'Não foi possível guardar.'):
            return redirect(url_for('admin.campus_list'))
    return render_template('admin/form.html', form=form, title='Editar campus',
                           back_url=url_for('admin.campus_list'))


@admin_bp.route('/campus/<int:item_id>/apagar', methods=['POST'])
def campus_delete(item_id):
    return delete_item(Campus, item_id, 'Campus apagado.', 'admin.campus_list')


# ---------- cursos ----------

@admin_bp.route('/cursos')
def course_list():
    items = Course.query.order_by(Course.name).all()
    rows = [(c.id, c.name, f'{c.level} · {c.area or "sem área"}')
            for c in items]
    return render_template(
        'admin/list.html', title='Cursos', rows=rows,
        new_url=url_for('admin.course_new'),
        edit_endpoint='admin.course_edit',
        delete_endpoint='admin.course_delete', delete_form=DeleteForm())


@admin_bp.route('/cursos/novo', methods=['GET', 'POST'])
def course_new():
    form = CourseForm()
    if form.validate_on_submit():
        course = Course()
        form.populate_obj(course)
        db.session.add(course)
        if commit_or_flash('Curso criado.',
                           'Esse curso já existe neste nível.'):
            return redirect(url_for('admin.course_list'))
    return render_template('admin/form.html', form=form, title='Novo curso',
                           back_url=url_for('admin.course_list'))


@admin_bp.route('/cursos/<int:item_id>/editar', methods=['GET', 'POST'])
def course_edit(item_id):
    course = Course.query.get_or_404(item_id)
    form = CourseForm(obj=course)
    if form.validate_on_submit():
        form.populate_obj(course)
        if commit_or_flash('Curso atualizado.',
                           'Esse curso já existe neste nível.'):
            return redirect(url_for('admin.course_list'))
    return render_template('admin/form.html', form=form, title='Editar curso',
                           back_url=url_for('admin.course_list'))


@admin_bp.route('/cursos/<int:item_id>/apagar', methods=['POST'])
def course_delete(item_id):
    return delete_item(Course, item_id, 'Curso apagado.', 'admin.course_list')


# ---------- ofertas (campus + curso + duração) ----------

def make_offering_form(obj=None):
    form = OfferingForm(obj=obj)
    campuses = (Campus.query.join(Campus.institution)
                .order_by(Institution.name, Campus.name).all())
    form.campus_id.choices = [
        (c.id, f'{c.institution.name} — {c.name}') for c in campuses]
    form.course_id.choices = [
        (c.id, f'{c.name} ({c.level})')
        for c in Course.query.order_by(Course.name)]
    return form


@admin_bp.route('/ofertas')
def offering_list():
    items = Offering.query.all()
    rows = [(o.id,
             f'{o.course.name} — {o.campus.institution.name} / {o.campus.name}',
             f'{o.duration_months} meses' if o.duration_months
             else 'duração não indicada')
            for o in items]
    return render_template(
        'admin/list.html', title='Ofertas', rows=rows,
        new_url=url_for('admin.offering_new'),
        edit_endpoint='admin.offering_edit',
        delete_endpoint='admin.offering_delete', delete_form=DeleteForm())


@admin_bp.route('/ofertas/nova', methods=['GET', 'POST'])
def offering_new():
    form = make_offering_form()
    if form.validate_on_submit():
        offering = Offering()
        form.populate_obj(offering)
        db.session.add(offering)
        if commit_or_flash('Oferta criada.',
                           'Esse campus já oferece esse curso.'):
            return redirect(url_for('admin.offering_list'))
    return render_template('admin/form.html', form=form, title='Nova oferta',
                           back_url=url_for('admin.offering_list'))


@admin_bp.route('/ofertas/<int:item_id>/editar', methods=['GET', 'POST'])
def offering_edit(item_id):
    offering = Offering.query.get_or_404(item_id)
    form = make_offering_form(obj=offering)
    if form.validate_on_submit():
        form.populate_obj(offering)
        if commit_or_flash('Oferta atualizada.',
                           'Esse campus já oferece esse curso.'):
            return redirect(url_for('admin.offering_list'))
    return render_template('admin/form.html', form=form, title='Editar oferta',
                           back_url=url_for('admin.offering_list'))


@admin_bp.route('/ofertas/<int:item_id>/apagar', methods=['POST'])
def offering_delete(item_id):
    return delete_item(Offering, item_id, 'Oferta apagada.',
                       'admin.offering_list')


# ---------- sugestões ----------

@admin_bp.route('/sugestoes')
def suggestions_list():
    status = request.args.get('status', 'pending')
    items = (Suggestion.query.filter_by(status=status)
             .order_by(Suggestion.created_at.desc()).all())
    return render_template('admin/suggestions.html', suggestions=items,
                           status=status, action_form=DeleteForm())


@admin_bp.route('/sugestoes/<int:suggestion_id>/<action>', methods=['POST'])
def suggestion_review(suggestion_id, action):
    if action not in ('approved', 'rejected'):
        abort(404)
    form = DeleteForm()
    if form.validate_on_submit():
        suggestion = Suggestion.query.get_or_404(suggestion_id)
        suggestion.status = action
        db.session.commit()
        flash('Sugestão atualizada.', 'success')
    return redirect(url_for('admin.suggestions_list'))