from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

# New Route for the Login Page
@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        # Grab the data from the form
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Test credentials (you can connect this to a database later)
        if username == 'admin' and password == 'admin123':
            return redirect(url_for('home'))  # Success! Send them to the home page
        else:
            error = 'Invalid credentials. Try admin / admin123'
            
    return render_template('login.html', error=error)

if __name__ == '__main__':
    # host='0.0.0.0' is required for Docker to expose the port correctly
    app.run(debug=True, host='0.0.0.0', port=5001)