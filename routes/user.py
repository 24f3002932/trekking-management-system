from flask import Blueprint, render_template, redirect, request, session, flash
from werkzeug.security import generate_password_hash, check_password_hash

from models import db,User, Trek, Booking

user_bp = Blueprint("user",__name__,url_prefix="/user")

@user_bp.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect("/login")

    if session["user_role"] != "user":
        return redirect("/login")

    search = request.args.get("search")
    difficulty = request.args.get("difficulty")
    location = request.args.get("location")

    treks = Trek.query.filter_by(status="Open")

    if search:
        treks = treks.filter(Trek.name.ilike(f"%{search}%"))

    if difficulty:
        treks = treks.filter_by(difficulty=difficulty)

    if location:
        treks = treks.filter(Trek.location.ilike(f"%{location}%"))

    treks = treks.all()
    bookings = Booking.query.filter_by(
        user_id=session["user_id"],
        status="Booked"
    ).all()

    booked_treks = [b.trek_id for b in bookings]

    return render_template(
        "user/dashboard.html",
        treks=treks,
        booked_treks=booked_treks
    )

# Trek booking
@user_bp.route("/book-trek/<int:id>")
def book_trek(id):

    if "user_id" not in session:
        return redirect("/login")

    if session["user_role"] != "user":
        return redirect("/login")

    trek = Trek.query.get_or_404(id)

    if trek.status != "Open":
        flash("This trek is not open for booking.", "danger")
        return redirect("/user/dashboard")

    if trek.available_slots <= 0:
        flash("No slots available.", "danger")
        return redirect("/user/dashboard")

    booking = Booking.query.filter_by(user_id=session["user_id"], trek_id=id, status="Booked").first()

    if booking:
        flash("You have already booked this trek.", "warning")
        return redirect("/user/dashboard")

    booking = Booking(user_id=session["user_id"], trek_id=id, status="Booked")

    trek.available_slots -= 1
    db.session.add(booking)
    db.session.commit()
    flash("Trek booked successfully.", "success")
    return redirect("/user/my-bookings")

# My bookings
@user_bp.route("/my-bookings")
def my_bookings():

    if "user_id" not in session:
        return redirect("/login")

    if session["user_role"] != "user":
        return redirect("/login")

    bookings = Booking.query.filter_by(user_id=session["user_id"]).all()

    return render_template("user/my_bookings.html", bookings=bookings)

# Cancel booking
@user_bp.route("/cancel-booking/<int:id>")
def cancel_booking(id):

    if "user_id" not in session:
        return redirect("/login")

    booking = Booking.query.get_or_404(id)

    if booking.user_id != session["user_id"]:
        flash("Unauthorized Access", "danger")
        return redirect("/user/my-bookings")

    if booking.status == "Cancelled":
        flash("Booking already cancelled.", "warning")
        return redirect("/user/my-bookings")

    booking.status = "Cancelled"
    booking.trek.available_slots += 1
    db.session.commit()
    flash("Booking cancelled successfully.", "success")
    return redirect("/user/my-bookings")

# Trek history
@user_bp.route("/history")
def history():

    if "user_id" not in session:
        return redirect("/login")

    bookings = Booking.query.filter_by(user_id=session["user_id"]).all()

    return render_template("user/history.html", bookings=bookings)

# Profile
@user_bp.route("/profile", methods=["GET", "POST"])
def profile():

    if "user_id" not in session:
        return redirect("/login")

    if session["user_role"] != "user":
        return redirect("/login")

    user = User.query.get_or_404(session["user_id"])

    if request.method == "POST":
        user.name = request.form.get("name")
        user.email = request.form.get("email")

        old_password = request.form.get("old_password")
        new_password = request.form.get("new_password")

        if new_password:
            if not old_password:

                flash("Please enter your current password.", "danger")
                return redirect("/user/profile")

            if not check_password_hash(user.passhash, old_password):

                flash("Current password is incorrect.", "danger")
                return redirect("/user/profile")

            user.passhash = generate_password_hash(new_password)

        db.session.commit()
        flash("Profile updated successfully.", "success")
        return redirect("/user/dashboard")

    return render_template(
        "user/profile.html",
        user=user
    )