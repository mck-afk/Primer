
from flask import Blueprint, render_template, request, redirect, url_for
from .models import Entry
from . import db
from datetime import date, timedelta, datetime
import calendar


main = Blueprint('main', __name__)

colour_OPTIONS = ["Red", "Orange", "Yellow", "Green", "Blue", "Purple", "Pink"]
SLEEP_OPTIONS = [".", "z", "Z"]

questions = [
    {"title": "Which colour represents today?", "type": "dropdown", "options": colour_OPTIONS, "name": "colour"},
    {"title": "How rested are you?", "type": "dropdown", "options": SLEEP_OPTIONS, "name": "sleep"},
    {"title": "Consistency", "type": "text", "name": "consistency"},
    {"title": "Productivity", "type": "text", "name": "productivity"},
    {"title": "Anticipatory", "type": "text", "name": "anticipatory"}
]


@main.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        entry_date = date.today()
        # Check if entry already exists for today
        existing = Entry.query.filter_by(date=entry_date).first()
        if existing:
            # Optionally update existing entry
            existing.colour = request.form.get('colour')
            existing.sleep = request.form.get('sleep')
            existing.consistency = request.form.get('consistency')
            existing.productivity = request.form.get('productivity')
            existing.anticipatory = request.form.get('anticipatory')
        else:
            new_entry = Entry(
                date=entry_date,
                colour=request.form.get('colour'),
                sleep=request.form.get('sleep'),
                consistency=request.form.get('consistency'),
                productivity=request.form.get('productivity'),
                anticipatory=request.form.get('anticipatory')
            )
            db.session.add(new_entry)
        db.session.commit()
        return redirect(url_for('main.home'))
    return render_template('base.html', questions=questions)



@main.route('/summary')
def summary():
    entries = Entry.query.order_by(Entry.date.desc()).all()
    return render_template('summary.html', entries=entries)


@main.route('/colour_chart')
def colour_chart():
    entries = Entry.query.order_by(Entry.date).all()
    # Map date -> colour
    colour_map = {entry.date: entry.colour for entry in entries}

    year = datetime.now().year
    start_date = datetime(year, 1, 1)
    end_date = datetime(year, 12, 31)
    today = datetime.now().date()

    calendar_rows = []
    current_row = []

    for single_date in (start_date + timedelta(n) for n in range((end_date - start_date).days + 1)):
        single_date = single_date.date()
        if single_date > today:
            cell = {"colour": "#cccccc", "entry_id": None}  # future
        elif single_date in colour_map:
            cell = {
                "colour": colour_map[single_date],
                "date": single_date
            }
        else:
            cell = {"colour": "#ffffff", "entry_id": None}  # missed
        current_row.append(cell)

        if single_date.weekday() == 6:
            calendar_rows.append(current_row)
            current_row = []

    if current_row:
        calendar_rows.append(current_row)

    return render_template("colour_chart.html", calendar_rows=calendar_rows)



@main.route('/sleep_chart')
def sleep_chart():
    entries = Entry.query.order_by(Entry.date).all()
    sleep_map = {entry.date: entry.sleep for entry in entries}

    year = datetime.now().year
    start_date = datetime(year, 1, 1)
    end_date = datetime(year, 12, 31)
    today = datetime.now().date()

    calendar_rows = []
    current_row = []

    for single_date in (start_date + timedelta(n) for n in range((end_date - start_date).days + 1)):
        single_date = single_date.date()
        if single_date > today:
            cell = "0"  # future
        elif single_date in sleep_map:
            cell = sleep_map[single_date][0]
        else:
            cell = "o"  # missed
        current_row.append(cell)
        if single_date.weekday() == 6:
            calendar_rows.append(current_row)
            current_row = []

    if current_row:
        calendar_rows.append(current_row)

    return render_template("sleep_chart.html", calendar_rows=calendar_rows)

@main.route('/favicon.ico')
def favicon():
    return send_from_directory(app.static_folder, 'favicon.png')