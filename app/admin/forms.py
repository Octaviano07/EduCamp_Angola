from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SelectField, IntegerField
from wtforms.validators import DataRequired, Length, Optional, NumberRange
from app.institutions.forms import empty_to_none


class LoginForm(FlaskForm):
    username = StringField('Utilizador', validators=[DataRequired()])
    password = PasswordField('Palavra-passe', validators=[DataRequired()])


class DeleteForm(FlaskForm):
    """Formulário vazio: só leva o token de segurança dos botões."""


class CampusForm(FlaskForm):
    name = StringField('Nome do campus (ex: Sede)',
                       validators=[DataRequired(), Length(max=150)])
    institution_id = SelectField('Instituição', coerce=int)
    province_id = SelectField('Província', coerce=int)
    municipality = StringField('Município', filters=[empty_to_none],
                               validators=[Optional(), Length(max=100)])
    neighborhood = StringField('Bairro', filters=[empty_to_none],
                               validators=[Optional(), Length(max=100)])
    address = StringField('Endereço', filters=[empty_to_none],
                          validators=[Optional(), Length(max=255)])
    landmark = StringField('Ponto de referência', filters=[empty_to_none],
                           validators=[Optional(), Length(max=255)])
    phone = StringField('Telefone / WhatsApp', filters=[empty_to_none],
                        validators=[Optional(), Length(max=50)])


class CourseForm(FlaskForm):
    name = StringField('Nome do curso',
                       validators=[DataRequired(), Length(max=150)])
    level = SelectField('Nível', choices=[
        ('medio', 'Ensino médio'),
        ('superior', 'Ensino superior'),
        ('profissional', 'Formação profissional'),
    ])
    area = StringField('Área (ex: Saúde)', filters=[empty_to_none],
                       validators=[Optional(), Length(max=80)])


class OfferingForm(FlaskForm):
    campus_id = SelectField('Campus', coerce=int)
    course_id = SelectField('Curso', coerce=int)
    duration_months = IntegerField(
        'Duração (em meses)',
        validators=[Optional(), NumberRange(min=1, max=240)])