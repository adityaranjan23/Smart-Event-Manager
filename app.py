from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
# Secret key is required for session tracking (logging users in)
app.secret_key = 'devops_capstone_secret_key' 

# --- MOCK DATABASES (In-Memory) ---
users = {'admin': 'admin123'} 

events_db = [
    {'id': 1, 'name': 'DevOps Summit 2026', 'date': '2026-09-15', 'location': 'San Francisco, CA', 'tickets': 500},
    {'id': 2, 'name': 'Founders Meetup', 'date': '2026-10-20', 'location': 'New York, NY', 'tickets': 200},
    {'id': 3, 'name': 'Global Tech Fest', 'date': '2026-11-05', 'location': 'London, UK', 'tickets': 1000}
]

bookings_db = [] # Stores user booking history

# --- ROUTES ---

@app.route('/')
def home():
    return render_template('home.html', events=events_db)

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username in users and users[username] == password:
            session['username'] = username # Log the user in
            return redirect(url_for('home'))
        else:
            error = 'Invalid credentials. Please try again.'
            
    return render_template('login.html', error=error)

@app.route('/register', methods=['GET', 'POST'])
def register():
    error = None
    success = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username in users:
            error = 'Username already exists! Choose another.'
        else:
            users[username] = password
            success = 'Registration successful! You can now login.'
            
    return render_template('register.html', error=error, success=success)

@app.route('/logout')
def logout():
    session.pop('username', None) # Remove the user from the session
    return redirect(url_for('home'))

@app.route('/book/<int:event_id>', methods=['POST'])
def book(event_id):
    # Make sure user is logged in before booking
    if 'username' not in session:
        return redirect(url_for('login'))
        
    for event in events_db:
        if event['id'] == event_id:
            if event['tickets'] > 0:
                event['tickets'] -= 1 # Reduce ticket count
                # Save to booking history
                bookings_db.append({
                    'username': session['username'],
                    'event_name': event['name'],
                    'date': event['date'],
                    'location': event['location']
                })
                return redirect(url_for('dashboard'))
    return redirect(url_for('home'))

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
        
    # Find only the bookings that belong to the current logged-in user
    user_bookings = [b for b in bookings_db if b['username'] == session['username']]
    return render_template('dashboard.html', bookings=user_bookings)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)