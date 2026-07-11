from flask import Blueprint, render_template, session, redirect, flash, request
from models import *
from datetime import datetime

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

@admin_bp.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        flash("Please log in.", "danger")
        return redirect("/login")

    if session["user_role"] != "admin":
        flash("Access denied.", "danger")
        return redirect("/login")

    total_treks = Trek.query.count()

    total_staff = User.query.filter_by(role="staff").count()

    total_users = User.query.filter_by(role="user").count()

    total_bookings = Booking.query.count()
    
    recent_bookings = (
        Booking.query
        .order_by(Booking.booking_date.desc())
        .limit(5)
        .all()
    )

    return render_template(
        "admin/dashboard.html",
        total_treks=total_treks,
        total_staff=total_staff,
        total_users=total_users,
        total_bookings=total_bookings,
        recent_bookings=recent_bookings)

# Manage Treks
@admin_bp.route("/manage-treks")
def manage_treks():

    if "user_id" not in session:
        return redirect("/login")

    if session["user_role"] != "admin":
        return redirect("/login")

    search = request.args.get("search")

    if search:
        treks = Trek.query.filter(
            Trek.name.ilike(f"%{search}%")
        ).all()
    else:
        treks = Trek.query.all()

    return render_template("admin/manage_treks.html",treks=treks)

# Add trek
@admin_bp.route("/add-trek", methods=["GET", "POST"])
def add_trek():

    if "user_id" not in session:
        return redirect("/login")

    if session["user_role"] != "admin":
        return redirect("/login")

    staff_members = User.query.filter_by(
        role="staff",
        is_approved=True,
        is_blacklisted=False
    ).all()

    if request.method == "POST":
        start_date = datetime.strptime(request.form.get("start_date"),"%Y-%m-%d").date()
        
        end_date = datetime.strptime(request.form.get("end_date"),"%Y-%m-%d").date()

        trek = Trek(
            name=request.form.get("name"),
            location=request.form.get("location"),
            difficulty=request.form.get("difficulty"),
            duration=request.form.get("duration"),
            available_slots=request.form.get("available_slots"),
            start_date=start_date,
            end_date=end_date,
            description=request.form.get("description"),
            status=request.form.get("status"),
            staff_id=request.form.get("staff_id") or None
        )

        db.session.add(trek)
        db.session.commit()

        flash("Trek Added Successfully", "success")

        return redirect("/admin/manage-treks")

    return render_template(
        "admin/add_edit_trek.html",
        trek=None,
        staff_members=staff_members
    )

# Edit trek
@admin_bp.route("/edit-trek/<int:id>", methods=["GET", "POST"])
def edit_trek(id):

    if "user_id" not in session:
        return redirect("/login")

    if session["user_role"] != "admin":
        return redirect("/login")

    trek = Trek.query.get_or_404(id)

    staff_members = User.query.filter_by(
        role="staff",
        is_approved=True,
        is_blacklisted=False
    ).all()
    
    if request.method == "POST":
        start_date = datetime.strptime(request.form.get("start_date"),"%Y-%m-%d").date()
        
        end_date = datetime.strptime(request.form.get("end_date"),"%Y-%m-%d").date()

        trek.name = request.form.get("name")
        trek.location = request.form.get("location")
        trek.difficulty = request.form.get("difficulty")
        trek.duration = request.form.get("duration")
        trek.available_slots = request.form.get("available_slots")
        trek.start_date = start_date
        trek.end_date = end_date
        trek.description = request.form.get("description")
        trek.status = request.form.get("status")
        trek.staff_id = request.form.get("staff_id") or None

        db.session.commit()

        flash("Trek Updated Successfully", "success")
        return redirect("/admin/manage-treks")

    return render_template("admin/add_edit_trek.html",
        trek=trek,
        staff_members=staff_members)

# Delete trek
@admin_bp.route("/delete-trek/<int:id>")
def delete_trek(id):

    if "user_id" not in session:
        return redirect("/login")

    if session["user_role"] != "admin":
        return redirect("/login")

    trek = Trek.query.get_or_404(id)

    db.session.delete(trek)

    db.session.commit()

    flash("Trek Deleted Successfully", "success")

    return redirect("/admin/manage-treks")

# Manage staff

@admin_bp.route("/manage-staff")
def manage_staff():

    if "user_id" not in session:
        return redirect("/login")

    if session["user_role"] != "admin":
        return redirect("/login")

    search = request.args.get("search")
    staff = User.query.filter_by(role="staff")
    if search:
        staff = staff.filter(User.name.ilike(f"%{search}%"))

    staff = staff.all()

    return render_template(
        "admin/manage_staff.html",
        staff_members=staff)

# Approve staff
@admin_bp.route("/approve-staff/<int:id>")
def approve_staff(id):

    if "user_id" not in session:
        return redirect("/login")

    if session["user_role"] != "admin":
        return redirect("/login")

    staff = User.query.get_or_404(id)
    staff.is_approved = True
    db.session.commit()
    flash("Staff Approved Successfully", "success")

    return redirect("/admin/manage-staff")

# Reject staff
@admin_bp.route("/reject-staff/<int:id>")
def reject_staff(id):

    if "user_id" not in session:
        return redirect("/login")

    if session["user_role"] != "admin":
        return redirect("/login")

    staff = User.query.get_or_404(id)
    db.session.delete(staff)
    db.session.commit()

    flash("staff Deleted Successfully", "success")

    return redirect("/admin/manage-treks")

# Blacklist staff
@admin_bp.route("/toggle-blacklist/<int:id>")
def toggle_blacklist(id):

    if "user_id" not in session:
        return redirect("/login")

    if session["user_role"] != "admin":
        return redirect("/login")

    staff = User.query.get_or_404(id)
    staff.is_blacklisted = not staff.is_blacklisted

    db.session.commit()

    flash("Status Updated Successfully", "success")

    return redirect("/admin/manage-staff")

# Manage users
@admin_bp.route("/manage-users")
def manage_users():

    if "user_id" not in session:
        return redirect("/login")

    if session["user_role"] != "admin":
        return redirect("/login")

    search = request.args.get("search")
    users = User.query.filter_by(role="user")

    if search:
        users = users.filter(User.name.ilike(f"%{search}%"))

    users = users.all()

    return render_template(
        "admin/manage_users.html",
        users=users
    )

# Blacklist user
@admin_bp.route("/toggle-user-blacklist/<int:id>")
def toggle_user_blacklist(id):

    if "user_id" not in session:
        return redirect("/login")

    if session["user_role"] != "admin":
        return redirect("/login")

    user = User.query.get_or_404(id)

    user.is_blacklisted = not user.is_blacklisted

    db.session.commit()

    flash("User status updated successfully.", "success")

    return redirect("/admin/manage-users")

# Manage bookings
@admin_bp.route("/bookings")
def bookings():

    if "user_id" not in session:
        return redirect("/login")

    if session["user_role"] != "admin":
        return redirect("/login")

    search = request.args.get("search")
    bookings = Booking.query

    if search:
        bookings = bookings.join(User).join(Trek).filter(
            (User.name.ilike(f"%{search}%")) |
            (Trek.name.ilike(f"%{search}%"))
        )

    bookings = bookings.all()

    return render_template("admin/bookings.html", bookings=bookings)