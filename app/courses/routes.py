from flask import Blueprint, render_template
from app.models import Course

courses_bp = Blueprint('courses', __name__)


@courses_bp.route('/')
def list_courses():
    courses = Course.query.order_by(Course.name).all()
    return render_template('courses/list.html', courses=courses)


@courses_bp.route('/<int:course_id>')
def detail(course_id):
    course = Course.query.get_or_404(course_id)
    return render_template('courses/detail.html', course=course)