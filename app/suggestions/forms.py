from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField
from wtforms.validators import DataRequired, Length, Optional


class SuggestionForm(FlaskForm):
    institution_name = StringField(
        'Nome da instituição', validators=[DataRequired(), Length(max=150)])
    province_id = SelectField('Província', coerce=int)
    contact = StringField(
        'Site ou contacto da instituição', validators=[Optional(), Length(max=255)])
    comment = TextAreaField(
        'Comentário (cursos, localização...)', validators=[Optional(), Length(max=1000)])