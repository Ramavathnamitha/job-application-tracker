from datetime import date, datetime
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-secret-key"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///jobs.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

STATUSES = ["Wishlist", "Applied", "Online Assessment", "Interview", "Offer", "Rejected"]

class JobApplication(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    company = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(120), nullable=False)
    job_link = db.Column(db.String(500))
    location = db.Column(db.String(120))
    status = db.Column(db.String(40), nullable=False, default="Wishlist")
    applied_date = db.Column(db.Date)
    deadline = db.Column(db.Date)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

@app.route("/")
def index():
    search = request.args.get("search", "").strip()
    status_filter = request.args.get("status", "").strip()
    query = JobApplication.query
    if search:
        pattern = f"%{search}%"
        query = query.filter(
            db.or_(JobApplication.company.ilike(pattern),
                   JobApplication.role.ilike(pattern),
                   JobApplication.location.ilike(pattern))
        )
    if status_filter in STATUSES:
        query = query.filter_by(status=status_filter)

    applications = query.order_by(JobApplication.created_at.desc()).all()
    all_jobs = JobApplication.query.all()
    counts = {status: sum(1 for job in all_jobs if job.status == status) for status in STATUSES}
    return render_template("index.html", applications=applications, statuses=STATUSES,
                           selected_status=status_filter, search=search, counts=counts,
                           total=len(all_jobs))

@app.route("/add", methods=["GET", "POST"])
def add_application():
    if request.method == "POST":
        company = request.form.get("company", "").strip()
        role = request.form.get("role", "").strip()
        if not company or not role:
            flash("Company and job role are required.", "error")
            return render_template("form.html", job=None, statuses=STATUSES)

        job = JobApplication(
            company=company,
            role=role,
            job_link=request.form.get("job_link", "").strip(),
            location=request.form.get("location", "").strip(),
            status=request.form.get("status", "Wishlist"),
            applied_date=parse_date(request.form.get("applied_date")),
            deadline=parse_date(request.form.get("deadline")),
            notes=request.form.get("notes", "").strip()
        )
        if job.status not in STATUSES:
            job.status = "Wishlist"
        db.session.add(job)
        db.session.commit()
        flash("Job application added successfully.", "success")
        return redirect(url_for("index"))
    return render_template("form.html", job=None, statuses=STATUSES)

@app.route("/edit/<int:job_id>", methods=["GET", "POST"])
def edit_application(job_id):
    job = JobApplication.query.get_or_404(job_id)
    if request.method == "POST":
        company = request.form.get("company", "").strip()
        role = request.form.get("role", "").strip()
        if not company or not role:
            flash("Company and job role are required.", "error")
            return render_template("form.html", job=job, statuses=STATUSES)

        job.company = company
        job.role = role
        job.job_link = request.form.get("job_link", "").strip()
        job.location = request.form.get("location", "").strip()
        new_status = request.form.get("status", "Wishlist")
        job.status = new_status if new_status in STATUSES else "Wishlist"
        job.applied_date = parse_date(request.form.get("applied_date"))
        job.deadline = parse_date(request.form.get("deadline"))
        job.notes = request.form.get("notes", "").strip()
        db.session.commit()
        flash("Application updated successfully.", "success")
        return redirect(url_for("index"))
    return render_template("form.html", job=job, statuses=STATUSES)

@app.route("/delete/<int:job_id>", methods=["POST"])
def delete_application(job_id):
    job = JobApplication.query.get_or_404(job_id)
    db.session.delete(job)
    db.session.commit()
    flash("Application deleted.", "success")
    return redirect(url_for("index"))

def parse_date(value):
    if not value:
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
