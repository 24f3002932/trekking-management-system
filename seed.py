from datetime import date, timedelta
import sys
from werkzeug.security import generate_password_hash
from models import db, User, Trek, Booking


def seed_dummy_data():
    """Populate the database with default admin and sample treks, staff, users, and bookings."""
    if not User.query.filter_by(role="admin").first():
        admin = User(
            name="Admin",
            email="admin@trek.com",
            passhash=generate_password_hash("admin123"),
            role="admin",
            phone="9800000001",
            is_approved=True,
        )
        db.session.add(admin)
        db.session.commit()

    # Only seed sample records when the database has no treks or non-admin users yet.
    if Trek.query.count() > 0 or User.query.filter(User.role != "admin").count() > 0:
        return False

    staff_members = [
        User(
            name="Aarav Sharma",
            email="aarav@trek.com",
            passhash=generate_password_hash("staff123"),
            role="staff",
            phone="9811111111",
            is_approved=True,
        ),
        User(
            name="Priya Nair",
            email="priya@trek.com",
            passhash=generate_password_hash("staff123"),
            role="staff",
            phone="9822222222",
            is_approved=True,
        ),
        User(
            name="Rohan Verma",
            email="rohan@trek.com",
            passhash=generate_password_hash("staff123"),
            role="staff",
            phone="9833333333",
            is_approved=False,
        ),
    ]

    trekkers = [
        User(
            name="Ananya Gupta",
            email="ananya@example.com",
            passhash=generate_password_hash("user123"),
            role="user",
            phone="9844444444",
            is_approved=True,
        ),
        User(
            name="Kabir Mehta",
            email="kabir@example.com",
            passhash=generate_password_hash("user123"),
            role="user",
            phone="9855555555",
            is_approved=True,
        ),
        User(
            name="Meera Joshi",
            email="meera@example.com",
            passhash=generate_password_hash("user123"),
            role="user",
            phone="9866666666",
            is_approved=True,
        ),
    ]

    db.session.add_all(staff_members + trekkers)
    db.session.flush()

    today = date.today()
    treks = [
        Trek(
            name="Triund Ridge Trek",
            location="Dharamshala, Himachal Pradesh",
            difficulty="Easy",
            duration=2,
            available_slots=18,
            status="Open",
            start_date=today + timedelta(days=10),
            end_date=today + timedelta(days=11),
            description="Scenic beginner-friendly ridge trek overlooking the Dhauladhar range.",
            staff_id=staff_members[0].id,
        ),
        Trek(
            name="Valley of Flowers",
            location="Joshimath, Uttarakhand",
            difficulty="Easy",
            duration=6,
            available_slots=14,
            status="Open",
            start_date=today + timedelta(days=18),
            end_date=today + timedelta(days=23),
            description="Alpine meadow trail famous for seasonal wildflowers and glacial views.",
            staff_id=staff_members[1].id,
        ),
        Trek(
            name="Kedarkantha Winter Trek",
            location="Sankri, Uttarakhand",
            difficulty="Moderate",
            duration=5,
            available_slots=12,
            status="Open",
            start_date=today + timedelta(days=25),
            end_date=today + timedelta(days=29),
            description="Classic snow summit trek through pine forests and frozen campsites.",
            staff_id=staff_members[0].id,
        ),
        Trek(
            name="Hampta Pass Crossing",
            location="Manali, Himachal Pradesh",
            difficulty="Moderate",
            duration=5,
            available_slots=10,
            status="Open",
            start_date=today + timedelta(days=32),
            end_date=today + timedelta(days=36),
            description="Dramatic crossover from lush Kullu valley to arid Spiti landscapes.",
            staff_id=staff_members[1].id,
        ),
        Trek(
            name="Chadar Frozen River Trek",
            location="Leh, Ladakh",
            difficulty="Hard",
            duration=8,
            available_slots=8,
            status="Open",
            start_date=today + timedelta(days=45),
            end_date=today + timedelta(days=52),
            description="High-altitude expedition walking across the frozen Zanskar river.",
            staff_id=staff_members[0].id,
        ),
        Trek(
            name="Roopkund Mystery Lake",
            location="Lohajung, Uttarakhand",
            difficulty="Hard",
            duration=7,
            available_slots=0,
            status="Close",
            start_date=today + timedelta(days=60),
            end_date=today + timedelta(days=66),
            description="Challenging high-altitude glacial lake trek currently closed for maintenance.",
            staff_id=staff_members[1].id,
        ),
    ]

    db.session.add_all(treks)
    db.session.flush()

    bookings = [
        Booking(user_id=trekkers[0].id, trek_id=treks[0].id, status="Booked"),
        Booking(user_id=trekkers[0].id, trek_id=treks[2].id, status="Booked"),
        Booking(user_id=trekkers[1].id, trek_id=treks[1].id, status="Booked"),
        Booking(user_id=trekkers[1].id, trek_id=treks[3].id, status="Cancelled"),
        Booking(user_id=trekkers[2].id, trek_id=treks[4].id, status="Booked"),
    ]

    db.session.add_all(bookings)
    db.session.commit()
    return True


if __name__ == "__main__":
    from app import app

    reset = "--reset" in sys.argv
    with app.app_context():
        if reset:
            db.drop_all()
            db.create_all()
        seeded = seed_dummy_data()
        print("Database seeded with dummy data." if seeded else "Database already contains data.")
