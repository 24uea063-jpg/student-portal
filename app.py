from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secretkey123"

# Temporary User Storage
users = {}

# Home
@app.route('/')
def home():
    return redirect(url_for('register'))

# Register
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        users[email] = {
            "username": username,
            "password": password
        }

        return redirect(url_for('login'))

    return render_template('register.html')

# Login
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        if email in users and users[email]['password'] == password:

            session['username'] = users[email]['username']
            return redirect(url_for('dashboard'))

        return "Invalid Email or Password"

    return render_template('login.html')

# Dashboard
@app.route('/dashboard')
def dashboard():

    if 'username' not in session:
        return redirect(url_for('login'))

    return render_template(
        'dashboard.html',
        username=session['username']
    )

# Logout
@app.route('/logout')
def logout():

    session.pop('username', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)