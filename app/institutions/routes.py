from flask import Blueprint, render_template, request
from app.models import Institution, Campus, Course, Offering

institutions_bp = Blueprint('institutions', __name__)


@institutions_bp.route('/')
def list_institutions():
    institutions = Institution.query.order_by(Institution.name).all()
    return render_template('institutions/list.html', institutions=institutions)


@institutions_bp.route('/<int:institution_id>')
def detail(institution_id):
    institution = Institution.query.get_or_404(institution_id)
    campus_id = request.args.get('campus', type=int)

    query = (
        Offering.query
        .join(Offering.campus)
        .join(Offering.course)
        .filter(Campus.institution_id == institution.id)
    )
    if campus_id:
        query = query.filter(Offering.campus_id == campus_id)

    offerings = query.order_by(Course.name).all()

    return render_template(
        'institutions/detail.html',
        institution=institution, offerings=offerings, campus_id=campus_id,
    )