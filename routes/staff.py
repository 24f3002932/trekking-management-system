from flask import Blueprint, render_template, session, redirect, request, flash

from models import db, Trek, Booking

staff_bp = Blueprint("staff",__name__,url_prefix="/staff")

@staff_bp.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect("/login")

    if session["user_role"] != "staff":
        return redirect("/login")
 
    assigned_treks = Trek.query.filter_by(
        staff_id=session["user_id"]
    ).all()
    open_treks = Trek.query.filter_by(status = "Open").all()

    total_treks = len(assigned_treks)

    total_participants = 0

    for trek in assigned_treks:

        total_participants += Booking.query.filter_by(
            trek_id=trek.id
        ).count()

    return render_template(
        "staff/dashboard.html",
        assigned_treks=assigned_treks,
        total_treks=total_treks,
        total_participants=total_participants,
        open_treks=len(open_treks)
    )

# Manage treks
@staff_bp.route("/manage-trek/<int:id>", methods=["GET", "POST"])
def manage_trek(id):

    if "user_id" not in session:
        return redirect("/login")

    if session["user_role"] != "staff":
        return redirect("/login")

    trek = Trek.query.get_or_404(id)

    # Staff can only manage their own trek
    if trek.staff_id != session["user_id"]:

        flash("Unauthorized Access", "danger")

        return redirect("/staff/dashboard")

    if request.method == "POST":
        booked = Booking.query.filter_by(trek_id=trek.id,status="Booked").count()

        slots = int(request.form.get("available_slots"))

        if slots < booked and slots >= 0:
            flash(f"Slots cannot be less than booked participants ({booked}).","danger")
            return redirect(f"/staff/manage-trek/{trek.id}")
        
        if slots < 0:
            flash("Slots cannot be negative.", "danger")
            return redirect(f"/staff/manage-trek/{id}")


        trek.available_slots = slots
        trek.status = request.form.get("status")
        db.session.commit()

        flash("Trek Updated Successfully", "success")
        return redirect('/staff/dashboard')

    participants = Booking.query.filter_by(
        trek_id=trek.id
    ).all()

    return render_template(
        "staff/manage_trek.html",
        trek=trek,
        participants=participants
    )