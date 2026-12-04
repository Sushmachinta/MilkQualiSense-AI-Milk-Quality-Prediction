from datetime import datetime
import os
import pickle
import socket
import traceback
import uuid

import bcrypt
from flask import Flask, redirect, render_template, request, send_file, session
import numpy as np

from config import Config
from database import db
from models import PredictionLog, User
from reports import generate_report

try:
    from xai import XAIExplainer
    xai_explainer = XAIExplainer()
except ImportError:
    xai_explainer = None
    print("XAI module not loaded")

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

models = {}

MODEL_ACCURACIES = {
    'Random Forest': 0.99,
    'Decision Tree': 0.98,
    'KNN': 0.98,
    'Logistic Regression': 0.88,
    'SVC': 0.96,
}


def load_models():
    global models
    model_dir = app.config['MODEL_PATH']
    try:
        default_path = os.path.join(model_dir, 'milk_prediction_model.pkl')
        adulteration_path = os.path.join(model_dir, 'adulteration_model.pkl')

        with open(default_path, 'rb') as f:
            models['default'] = pickle.load(f)

        with open(adulteration_path, 'rb') as f:
            models['adulteration'] = pickle.load(f)

        print("Models loaded successfully.")
    except Exception as e:
        print(f"Error loading models: {e}")


with app.app_context():
    db.create_all()
    load_models()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'GET':
        return render_template('login.html')

    username = request.form.get('username')
    password = request.form.get('password')

    user = User.query.filter_by(username=username).first()
    if not user or not password:
        return render_template('login.html', error="Invalid Credentials")

    stored_password = user.password.encode('utf-8') if isinstance(user.password, str) else user.password
    if not bcrypt.checkpw(password.encode('utf-8'), stored_password):
        return render_template('login.html', error="Invalid Credentials")

    session['logged'] = True
    session['userId'] = user.id
    session['username'] = user.username
    return redirect('/predict')


@app.route('/register', methods=['POST', 'GET'])
def register():
    if request.method == 'GET':
        return render_template('login.html')

    username = request.form.get('name')
    email = request.form.get('email')
    new_pass = request.form.get('newPass')
    conf_pass = request.form.get('confPass')

    if new_pass != conf_pass:
        return render_template('login.html', error="Passwords do not match")

    try:
        salt = bcrypt.gensalt()
        password_hash = bcrypt.hashpw(new_pass.encode('utf-8'), salt)
        new_user = User(username=username, email=email, password=password_hash)
        db.session.add(new_user)
        db.session.commit()
        return redirect('/login')
    except Exception:
        db.session.rollback()
        return render_template('login.html', error="User already exists")


@app.route('/predict', methods=['GET'])
def predict_page():
    if not session.get('logged'):
        return redirect('/login')
    return render_template('predict.html')


@app.route('/output', methods=['POST'])
def output():
    if 'default' not in models:
        return "Models not loaded", 500

    try:
        data = request.form.to_dict()

        ph = float(data.get('pH', 0))
        temp = float(data.get('Temprature', 0))
        taste = int(float(data.get('Taste', 0)))
        odor = int(float(data.get('Odor', 0)))
        fat = float(data.get('Fat', 0))
        turbidity = int(float(data.get('Turbidity', 0)))
        colour = int(float(data.get('Colour', 0)))

        features = np.array([[ph, temp, taste, odor, fat, turbidity, colour]], dtype=float)

        quality_pred_idx = models['default'].predict(features)[0]
        classes = ['Low', 'Medium', 'High']
        if isinstance(quality_pred_idx, (int, np.integer)):
            quality_result = (
                classes[quality_pred_idx]
                if 0 <= quality_pred_idx < len(classes)
                else str(quality_pred_idx)
            )
        else:
            quality_result = str(quality_pred_idx)

        adulteration_result = "Unknown"
        if 'adulteration' in models:
            adulteration_result = models['adulteration'].predict(features)[0]

        xai_plot = None
        if xai_explainer:
            input_dict = {
                'pH': ph,
                'Temprature': temp,
                'Taste': taste,
                'Odor': odor,
                'Fat ': fat,
                'Turbidity': turbidity,
                'Colour': colour,
            }
            try:
                xai_plot = xai_explainer.explain(input_dict)
            except Exception as e:
                print(f"XAI Error: {e}")

        batch_id = str(uuid.uuid4())[:8].upper()

        return render_template(
            'output.html',
            quality=quality_result,
            adulteration=adulteration_result,
            xai_plot=xai_plot,
            data=data,
            batch_id=batch_id,
            model_accuracies=MODEL_ACCURACIES,
        )

    except Exception as e:
        traceback.print_exc()
        return f"Error during prediction: {e}", 400


def get_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('10.255.255.255', 1))
        ip = s.getsockname()[0]
    except Exception:
        ip = '127.0.0.1'
    finally:
        s.close()
    return ip


@app.route('/download_report/<batch_id>', methods=['POST'])
def download_report(batch_id):
    data = request.form.to_dict()
    result = data.get('result_grade', 'N/A')

    port = int(os.getenv('PORT', 5000))
    host_ip = get_ip()
    base_url = f"http://{host_ip}:{port}"

    pdf_path = generate_report(data, result, batch_id, base_url=base_url)

    return send_file(pdf_path, as_attachment=True, download_name=f"Report_{batch_id}.pdf")


@app.route('/verify/<batch_id>')
def verify_batch(batch_id):
    quality = request.args.get('q', 'Unknown')
    adulteration = request.args.get('a', 'Unknown')
    date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    return render_template(
        'verify.html',
        batch_id=batch_id,
        quality=quality,
        adulteration=adulteration,
        date=date,
    )


@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    host_ip = get_ip()
    print(f" * Access on Mobile: http://{host_ip}:{port}")
    app.run(host='0.0.0.0', debug=True, port=port)