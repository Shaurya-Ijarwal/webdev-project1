import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
# Database setup
db_path = os.path.join(os.path.dirname(__file__), 'database.db')
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- Database Models ---

class Mentor(db.Model):
    __tablename__ = 'mentors'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    domain = db.Column(db.String(100), nullable=False)
    experience = db.Column(db.Integer, nullable=False)  # in years
    bio = db.Column(db.Text, nullable=False)
    availability = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    profile_pic = db.Column(db.String(255), nullable=True) # URL or class style
    bookings = db.relationship('Booking', backref='mentor', lazy=True, cascade="all, delete-orphan")

class Booking(db.Model):
    __tablename__ = 'bookings'
    id = db.Column(db.Integer, primary_key=True)
    mentor_id = db.Column(db.Integer, db.ForeignKey('mentors.id'), nullable=False)
    student_name = db.Column(db.String(100), nullable=False)
    student_email = db.Column(db.String(120), nullable=False)
    request_date = db.Column(db.String(50), nullable=False) # Store as string for easy display
    message = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), default='Pending') # Pending, Approved, Rejected
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class ForumPost(db.Model):
    __tablename__ = 'forum_posts'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    author_name = db.Column(db.String(100), nullable=False)
    author_role = db.Column(db.String(50), nullable=False) # Student, Alumni
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    comments = db.relationship('ForumComment', backref='post', lazy=True, cascade="all, delete-orphan")

class ForumComment(db.Model):
    __tablename__ = 'forum_comments'
    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey('forum_posts.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    author_name = db.Column(db.String(100), nullable=False)
    author_role = db.Column(db.String(50), nullable=False) # Student, Alumni
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


# --- Database Initialization & Seeding ---

def seed_database():
    # Only seed if no mentors exist
    if Mentor.query.first() is None:
        # Seed Mentors
        mentors = [
            Mentor(
                name="Aisha Rahman",
                domain="Software Engineering",
                experience=6,
                bio="Senior Engineer at Google. Passionate about distributed systems, backend architectures, and helping students transition from university to tech careers.",
                availability="Saturdays: 10:00 AM - 12:00 PM",
                email="aisha.rahman@example.com"
            ),
            Mentor(
                name="Siddharth Mehta",
                domain="Data Science & ML",
                experience=8,
                bio="Lead ML Researcher at OpenAI. Alumni from class of 2018. Love discussing Deep Learning, NLP, and career paths in artificial intelligence.",
                availability="Sundays: 2:00 PM - 5:00 PM",
                email="siddharth.m@example.com"
            ),
            Mentor(
                name="Elena Rostova",
                domain="Product Management",
                experience=5,
                bio="Product Lead at Stripe. Experienced in scaling consumer fintech products, agile methodologies, and resume reviews for aspiring PMs.",
                availability="Wednesdays: 6:00 PM - 8:00 PM",
                email="elena.r@example.com"
            ),
            Mentor(
                name="Marcus Vance",
                domain="UI/UX Design",
                experience=7,
                bio="Staff Product Designer at Figma. Focused on design systems, user research, and build portfolio reviews.",
                availability="Thursdays: 5:00 PM - 7:00 PM",
                email="marcus.vance@example.com"
            )
        ]
        for m in mentors:
            db.session.add(m)
        db.session.commit()

        # Seed Forum Posts & Comments
        post1 = ForumPost(
            title="How to prepare for Software Engineering Internships?",
            content="Hey everyone! I am a pre-final year student looking to land a SWE internship next summer. What resources do you recommend for DSA and system design preparation? How should I structure my resume?",
            author_name="Rohan Sharma",
            author_role="Student"
        )
        post2 = ForumPost(
            title="Transitioning from Software Dev to Product Management",
            content="I have been working as a Software Engineer for 3 years now, and I want to transition into a PM role. Has anyone done this successfully? What skills should I highlight, and are there specific certifications that help?",
            author_name="Priya Patel",
            author_role="Alumni"
        )
        db.session.add(post1)
        db.session.add(post2)
        db.session.commit()

        comment1 = ForumComment(
            post_id=post1.id,
            content="Focus heavily on Leetcode (Easy-Medium) and understanding core CS fundamentals like OS and DBMS. For resume, highlight personal projects where you solved concrete performance problems.",
            author_name="Aisha Rahman",
            author_role="Alumni"
        )
        comment2 = ForumComment(
            post_id=post1.id,
            content="I highly recommend reading 'Cracking the Coding Interview' and doing mock interviews with peers. Good luck!",
            author_name="Kabir Das",
            author_role="Student"
        )
        comment3 = ForumComment(
            post_id=post2.id,
            content="Start by taking ownership of the 'why' behind the features you build at your current job. Talk to your PM, offer to help with metrics and specs. That internal transition is often the easiest path!",
            author_name="Elena Rostova",
            author_role="Alumni"
        )
        db.session.add(comment1)
        db.session.add(comment2)
        db.session.add(comment3)
        
        # Seed Bookings
        booking1 = Booking(
            mentor_id=mentors[0].id,
            student_name="Amit Verma",
            student_email="amit.v@student.edu",
            request_date="2026-07-11 10:30 AM",
            message="Hi Aisha, I would love to connect to get some feedback on my resume and discuss backend systems strategies.",
            status="Pending"
        )
        booking2 = Booking(
            mentor_id=mentors[1].id,
            student_name="Sneha Rao",
            student_email="sneha.r@student.edu",
            request_date="2026-07-12 03:00 PM",
            message="Hello Siddharth, I am building an NLP model for my final project and need advice on fine-tuning LLMs.",
            status="Approved"
        )
        db.session.add(booking1)
        db.session.add(booking2)
        
        db.session.commit()


# --- Routes ---

@app.route('/')
def home():
    # Stats logic
    mentor_count = Mentor.query.count()
    booking_count = Booking.query.count()
    post_count = ForumPost.query.count()
    
    # Get top mentors (first 3)
    featured_mentors = Mentor.query.limit(3).all()
    
    return render_template('home.html', 
                           mentor_count=mentor_count, 
                           booking_count=booking_count, 
                           post_count=post_count,
                           featured_mentors=featured_mentors)

@app.route('/mentors')
def mentors_list():
    domain_filter = request.args.get('domain', '')
    search_query = request.args.get('search', '')
    
    query = Mentor.query
    
    if domain_filter:
        query = query.filter(Mentor.domain == domain_filter)
    if search_query:
        query = query.filter(
            (Mentor.name.like(f"%{search_query}%")) | 
            (Mentor.bio.like(f"%{search_query}%")) |
            (Mentor.domain.like(f"%{search_query}%"))
        )
        
    mentors = query.all()
    
    # Get unique domains for filter dropdown
    all_domains = db.session.query(Mentor.domain).distinct().all()
    domains = [d[0] for d in all_domains]
    
    return render_template('mentors.html', 
                           mentors=mentors, 
                           domains=domains, 
                           selected_domain=domain_filter, 
                           search_query=search_query)

@app.route('/booking', methods=['GET', 'POST'])
def book_session():
    if request.method == 'POST':
        mentor_id = request.form.get('mentor_id')
        student_name = request.form.get('student_name')
        student_email = request.form.get('student_email')
        request_date = request.form.get('request_date')
        message = request.form.get('message')
        
        if not (mentor_id and student_name and student_email and request_date and message):
            return render_template('booking.html', error="All fields are required.", mentors=Mentor.query.all())
            
        booking = Booking(
            mentor_id=int(mentor_id),
            student_name=student_name,
            student_email=student_email,
            request_date=request_date,
            message=message,
            status='Pending'
        )
        db.session.add(booking)
        db.session.commit()
        
        # Redirect to dashboard to see request or show success
        return render_template('booking.html', success=True, mentors=Mentor.query.all())
        
    # GET request
    mentor_id = request.args.get('mentor_id', type=int)
    mentors = Mentor.query.all()
    return render_template('booking.html', mentors=mentors, selected_mentor_id=mentor_id)

@app.route('/forum', methods=['GET'])
def forum():
    posts = ForumPost.query.order_by(ForumPost.created_at.desc()).all()
    return render_template('forum.html', posts=posts)

@app.route('/forum/post', methods=['POST'])
def create_post():
    title = request.form.get('title')
    content = request.form.get('content')
    author_name = request.form.get('author_name')
    author_role = request.form.get('author_role')
    
    if title and content and author_name and author_role:
        post = ForumPost(
            title=title,
            content=content,
            author_name=author_name,
            author_role=author_role
        )
        db.session.add(post)
        db.session.commit()
        
    return redirect(url_for('forum'))

@app.route('/forum/comment', methods=['POST'])
def create_comment():
    post_id = request.form.get('post_id')
    content = request.form.get('content')
    author_name = request.form.get('author_name')
    author_role = request.form.get('author_role')
    
    if post_id and content and author_name and author_role:
        comment = ForumComment(
            post_id=int(post_id),
            content=content,
            author_name=author_name,
            author_role=author_role
        )
        db.session.add(comment)
        db.session.commit()
        
    return redirect(url_for('forum'))

@app.route('/dashboard')
def dashboard():
    bookings = Booking.query.order_by(Booking.created_at.desc()).all()
    mentors = Mentor.query.all()
    posts = ForumPost.query.order_by(ForumPost.created_at.desc()).all()
    
    # Calculate stats
    total_bookings = len(bookings)
    approved_bookings = len([b for b in bookings if b.status == 'Approved'])
    pending_bookings = len([b for b in bookings if b.status == 'Pending'])
    
    approval_rate = round((approved_bookings / total_bookings * 100), 1) if total_bookings > 0 else 0
    
    return render_template('dashboard.html', 
                           bookings=bookings, 
                           mentors=mentors, 
                           posts=posts,
                           total_bookings=total_bookings,
                           approved_bookings=approved_bookings,
                           pending_bookings=pending_bookings,
                           approval_rate=approval_rate)

# --- JSON API Endpoints for Dashboard Interaction ---

@app.route('/api/booking/<int:booking_id>/status', methods=['POST'])
def update_booking_status(booking_id):
    data = request.get_json()
    status = data.get('status')
    
    if status not in ['Approved', 'Rejected', 'Pending']:
        return jsonify({'success': False, 'error': 'Invalid status'}), 400
        
    booking = Booking.query.get_or_404(booking_id)
    booking.status = status
    db.session.commit()
    
    return jsonify({'success': True, 'status': booking.status})

@app.route('/api/mentor/add', methods=['POST'])
def add_mentor():
    name = request.form.get('name')
    domain = request.form.get('domain')
    experience = request.form.get('experience')
    bio = request.form.get('bio')
    availability = request.form.get('availability')
    email = request.form.get('email')
    
    if not (name and domain and experience and bio and availability and email):
        return redirect(url_for('dashboard'))
        
    mentor = Mentor(
        name=name,
        domain=domain,
        experience=int(experience),
        bio=bio,
        availability=availability,
        email=email
    )
    db.session.add(mentor)
    db.session.commit()
    
    return redirect(url_for('dashboard'))

@app.route('/api/mentor/<int:mentor_id>/delete', methods=['POST'])
def delete_mentor(mentor_id):
    mentor = Mentor.query.get_or_404(mentor_id)
    db.session.delete(mentor)
    db.session.commit()
    return jsonify({'success': True})

@app.route('/api/forum-post/<int:post_id>/delete', methods=['POST'])
def delete_forum_post(post_id):
    post = ForumPost.query.get_or_404(post_id)
    db.session.delete(post)
    db.session.commit()
    return jsonify({'success': True})

# --- Run ---

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        seed_database()
    app.run(debug=True, port=5000)
