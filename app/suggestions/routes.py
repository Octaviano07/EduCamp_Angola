from flask import Blueprint, render_template, redirect, url_for, flash
from app.extensions import db
from app.models import Suggestion, Province
from app.suggestions.forms import SuggestionForm

suggestions_bp = Blueprint('suggestions', __name__)


@suggestions_bp.route('/nova', methods=['GET', 'POST'])
def new():
    form = SuggestionForm()
    form.province_id.choices = [
        (p.id, p.name) for p in Province.query.order_by(Province.name)
    ]

    if form.validate_on_submit():
        suggestion = Suggestion(
            institution_name=form.institution_name.data.strip(),
            province_id=form.province_id.data,
            contact=form.contact.data,
            comment=form.comment.data,
        )
        db.session.add(suggestion)
        db.session.commit()
        flash('Obrigado! A sugestão será analisada antes de ser publicada.', 'success')
        return redirect(url_for('public.index'))

    return render_template('suggestions/new.html', form=form)