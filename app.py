from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Length
from datetime import datetime
import random
import os

app = Flask(__name__)
app.secret_key = 'waterpark_secret'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///waterpark.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

rides_data = [
    {'name': 'Super Slide', 'desc': '50m thrilling drop!', 'crowd': 75, 'location': 'Zone A'},
    {'name': 'Wave Pool', 'desc': 'Ocean waves indoors', 'crowd': 60, 'location': 'Zone B'},
    {'name': 'Lazy River', 'desc': 'Relaxing float ride', 'crowd': 40, 'location': 'Zone C'},
    {'name': 'Dive Tower', 'desc': 'High dive platforms', 'crowd': 85, 'location': 'Zone D'}
]

prices = {'adult': 30, 'child': 20}

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    adults = db.Column(db.Integer)
    children = db.Column(db.Integer)
    mobile = db.Column(db.String(20))
    total = db.Column(db.Float)

class BookingForm(FlaskForm):
    adults = IntegerField('Adults', validators=[DataRequired()])
    children = IntegerField('Children', validators=[DataRequired()])
    mobile = StringField('Mobile Number', validators=[DataRequired(), Length(min=10)])
    submit = SubmitField('Book & Send SMS')

@app.route('/')
def home():
    return render_template('home.html', rides=rides_data[:2])

@app.route('/rides')
def rides():
    return render_template('rides.html', rides=rides_data)

@app.route('/crowd')
def crowd():
    for ride in rides_data:
        ride['crowd'] = max(0, min(100, ride['crowd'] + random.randint(-10, 10)))
    return jsonify(rides_data)

@app.route('/tickets', methods=['GET', 'POST'])
def tickets():
    form = BookingForm()
    if form.validate_on_submit():
        total = form.adults.data * prices['adult'] + form.children.data * prices['child']
        booking = Booking(adults=form.adults.data, children=form.children.data, 
                         mobile=form.mobile.data, total=total)
        db.session.add(booking)
        db.session.commit()
        flash(f'Booking #{booking.id} confirmed! Total: ${total:.2f}. SMS sent to {form.mobile.data}')
        return redirect(url_for('tickets'))
    return render_template('tickets.html', form=form, prices=prices)

@app.route('/transactions')
def transactions():
    bookings = Booking.query.order_by(Booking.timestamp.desc()).limit(50).all()
    return render_template('transactions.html', bookings=bookings)

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/emergency')
def emergency():
    return render_template('emergency.html')

@app.route('/map')
def map_page():
    return render_template('map.html', rides=rides_data)

@app.route('/security')
def security():
    return render_template('security.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)

