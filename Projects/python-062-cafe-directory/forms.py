from flask_wtf import FlaskForm
from wtforms import StringField,DecimalField,SubmitField,HiddenField
from wtforms.validators import DataRequired,Length,NumberRange
class CafeForm(FlaskForm):
 csrf=HiddenField()
 name=StringField('Cafe name',validators=[DataRequired(),Length(max=120)])
 location=StringField('Location',validators=[DataRequired(),Length(max=200)])
 wifi=DecimalField('Wi-Fi quality (0–5)',validators=[NumberRange(min=0,max=5)])
 power=DecimalField('Power sockets (0–5)',validators=[NumberRange(min=0,max=5)])
 coffee=DecimalField('Coffee quality (0–5)',validators=[NumberRange(min=0,max=5)])
 submit=SubmitField('Save cafe')
