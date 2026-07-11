# 🏔️ Trekking Management System

A role-based web application developed using **Flask**, **SQLite**, and **Bootstrap** for managing trekking activities. The application allows administrators to manage treks and staff, trek staff to manage assigned treks, and users to browse and book trekking events.

---

## 📌 Features

### 👨‍💼 Admin
- Dashboard with project statistics
- Manage treks (Add, Edit, Delete)
- Approve or reject staff registrations
- Assign staff to treks
- Manage users
- View all bookings
- Search treks, staff, and users
- Blacklist users and staff

### 🥾 Trek Staff
- Register and login
- Manage assigned treks
- Update available slots
- Update trek status
- View registered participants

### 👤 User (Trekker)
- Register and login
- Browse available treks
- Search and filter treks
- Book treks
- Cancel bookings
- View booking history
- Update profile
- Change password securely

---

## 🛠️ Tech Stack

- **Backend:** Flask
- **Database:** SQLite
- **ORM:** Flask-SQLAlchemy
- **Frontend:** HTML, CSS, Bootstrap 5, Jinja2
- **Authentication:** Werkzeug Password Hashing

---

## 📂 Project Structure

```text
trekking_management/
│
├── app.py
├── config.py
├── models.py
├── requirements.txt
│
├── routes/
│   ├── auth.py
│   ├── admin.py
│   ├── staff.py
│   └── user.py
│
├── templates/
│   ├── admin/
│   ├── auth/
│   ├── staff/
│   ├── user/
│   ├── base.html
│   └── layout.html
│
├── static/
│   ├── css/
│   └── images/
│
└── instance/
    └── trek.db
```

---

## 🗄️ Database Schema

The application uses three main tables:

### User
Stores user and staff account information.

- id
- name
- email
- passhash
- role
- phone
- is_approved
- is_blacklisted
- created_at

### Trek

Stores trekking information.

- id
- name
- location
- difficulty
- duration
- available_slots
- start_date
- end_date
- description
- status
- staff_id

### Booking

Stores trek booking records.

- id
- user_id
- trek_id
- booking_date
- status

---

## 🔐 User Roles

| Role | Permissions |
|------|-------------|
| Admin | Manage treks, staff, users and bookings |
| Staff | Manage assigned treks and participants |
| User | Browse and book treks |

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/trekking-management-system.git
```

### 2. Navigate to the project

```bash
cd trekking-management-system
```

### 3. Create a virtual environment

Windows

```bash
python -m venv .venv
```

Activate

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

The application will be available at

```
http://127.0.0.1:5000
```

---

## 📷 Screenshots

Add screenshots of:

- Login
- Admin Dashboard
- Manage Treks
- Staff Dashboard
- User Dashboard
- Booking Page

---

## 📖 Future Improvements

- Email notifications
- Trek image uploads
- Trek reviews and ratings
- Online payment integration
- Analytics dashboard
- REST API support

---

## 👨‍💻 Author

**Aman Singh**

B.Tech Computer Science Engineering

IIT Madras BS Degree (Data Science & Applications)

---

## 📄 License

This project was developed for educational purposes as part of the **IIT Madras BS Degree - App Development I Project**.