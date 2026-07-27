from flask import Flask, render_template, request
from models.predict import predict_disease
from database.db import get_connection

app = Flask(__name__)

app.secret_key = "disease_prediction_secret"


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':
        print("Login button clicked")
        return render_template('dashboard.html')

    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')

        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        INSERT INTO users(name,email,password)
        VALUES(%s,%s,%s)
        """

        cursor.execute(sql, (name, email, password))
        conn.commit()

        cursor.close()
        conn.close()

        return render_template('login.html')

    return render_template('register.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')


@app.route('/predict', methods=['GET', 'POST'])
def predict():

    if request.method == 'POST':

        fever = int(request.form['fever'])
        cough = int(request.form['cough'])
        headache = int(request.form['headache'])
        fatigue = int(request.form['fatigue'])

        symptoms = [
            fever,
            cough,
            headache,
            fatigue
        ]

        disease = predict_disease(symptoms)

        return render_template(
            'result.html',
            disease=disease
        )

    return render_template('predict.html')


if __name__ == '__main__':
    app.run(debug=True)