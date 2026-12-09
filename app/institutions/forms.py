from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, BooleanField, DateField
from wtforms.validators import DataRequired, Length, Optional, URL


def empty_to_none(value):
    return value.strip() or None if value else None


class InstitutionForm(FlaskForm):
    name = StringField(
        'Nome', validators=[DataRequired(), Length(max=150)])
    institution_type = SelectField(
        'Tipo',
        choices=[
            ('instituto_medio', 'Instituto médio'),
            ('universidade', 'Universidade'),
            ('instituto_superior', 'Instituto superior'),
            ('centro_formacao', 'Centro de formação'),
        ],
        validators=[DataRequired()])
    is_public = BooleanField('Instituição pública')
    description = TextAreaField(
        'Descrição', validators=[Optional(), Length(max=2000)],
        filters=[empty_to_none])
    logo_url = StringField(
        'Logo (link)', validators=[Optional(), URL(), Length(max=255)],
        filters=[empty_to_none])
    website = StringField(
        'Site oficial', validators=[Optional(), URL(), Length(max=255)],
        filters=[empty_to_none])
    facebook = StringField(
        'Facebook', validators=[Optional(), URL(), Length(max=255)],
        filters=[empty_to_none])
    instagram = StringField(
        'Instagram', validators=[Optional(), URL(), Length(max=255)],
        filters=[empty_to_none])
    last_verified = DateField(
        'Última verificação', validators=[Optional()])