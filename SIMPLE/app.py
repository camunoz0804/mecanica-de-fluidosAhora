from flask import Flask, render_template

app = Flask(__name__)
app.config['SECRET_KEY'] = 'simple-key'

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/exercises')
def exercises():
    return render_template('exercises.html')

if __name__ == '__main__':
    app.run(debug=True)
