from flask import Blueprint, render_template, request
from app.models import Province, Campus, Course, Offering

public_bp = Blueprint('public', __name__)


@public_bp.route('/')
def index():
    provinces = Province.query.order_by(Province.name).all()
    return render_template('public/index.html', provinces=provinces)


@public_bp.route('/pesquisa')
def search():
    q = request.args.get('q', '').strip()
    level = request.args.get('level', '')
    province_id = request.args.get('province', type=int)

    query = (
        Offering.query
        .join(Offering.course)
        .join(Offering.campus)
    )

    if q:
        query = query.filter(Course.name.ilike(f'%{q}%'))
    if level:
        query = query.filter(Course.level == level)
    if province_id:
        query = query.filter(Campus.province_id == province_id)

    offerings = query.order_by(Course.name).all()
    provinces = Province.query.order_by(Province.name).all()

    return render_template(
        'public/results.html',
        offerings=offerings, provinces=provinces,
        q=q, level=level, province_id=province_id,
    )