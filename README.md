# Alumni Mentorship Platform (AlumLink)

AlumLink is a modern, responsive web application built with **Flask** and **SQLite** that facilitates structured mentorship connections between university students and working alumni. The application features mentor discovery via filtering, session request management, a discussion forum, and a centralized moderation dashboard.

---

## Features

- **Home Page**: A landing hub with statistical tracking, key feature cards, and featured mentor listings.
- **Mentor Discovery (`/mentors`)**: Searchable list of alumni profiles. Students can filter by specific domain (e.g., Software Engineering, Data Science, Product Management) and search by keywords.
- **Session Booking (`/booking`)**: A guided form allowing students to propose a mentorship session matching the mentor's stated availability.
- **Open Discussion Forum (`/forum`)**: A community forum where students and alumni can start discussion threads, ask career questions, and reply to posts.
- **Admin Dashboard (`/dashboard`)**: A comprehensive management panel:
  - Approve or Reject session bookings asynchronously (updates statistics dynamically).
  - Add new working mentors to the directory and remove inactive ones.
  - Delete discussion threads to moderate community activity.

---

## Directory Structure

```text
alumni-mentorship-platform/
│
├── app.py              # Main Flask application backend (routes & db initialization)
├── database.db         # SQLite Database (auto-created and pre-seeded on startup)
├── requirements.txt    # Python package dependencies
│
├── static/
│   ├── style.css       # Premium CSS styles (Dark/Indigo theme, glassmorphism, responsive)
│   └── script.js       # Client side actions (AJAX status updates, tab controls, toggles)
│
├── templates/
│   ├── home.html       # Landing page
│   ├── mentors.html    # Search & filters for mentor profiles
│   ├── booking.html    # Mentorship session request form
│   ├── forum.html      # Public discussion board
│   └── dashboard.html  # Admin panel (stat counters, lists, action triggers)
│
└── README.md           # Setup & usage instructions
```

---

## Technology Stack

- **Backend**: Python 3, Flask, Flask-SQLAlchemy (SQLite database driver)
- **Frontend**: Vanilla HTML5, Vanilla CSS3 (Custom CSS Grid, Flexbox, HSL Variables, Glassmorphism), Vanilla JavaScript (Fetch API for asynchronous actions)
- **Icons**: FontAwesome 6

---

## Getting Started

### 1. Prerequisites
Ensure you have Python 3.8+ installed on your system.

### 2. Clone/Prepare Project Folder
Navigate to the project root directory:
```bash
cd alumni-mentorship-platform
```

### 3. Create a Virtual Environment (Recommended)
**On Windows:**
```powershell
python -m venv venv
.\venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the Application
```bash
python app.py
```

The application will run locally at **`http://127.0.0.1:5000/`**.
*Upon the first launch, a `database.db` file will be created and pre-seeded with sample mentors, session requests, and discussion threads to test out the features immediately.*
