"""
Payment Gateway Application
Web-based payment processing system with login
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash
from datetime import datetime
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Mock user database
users = {
    "admin": "admin123",
    "soham": "password123",
    "user": "user123"
}

# Store transactions
transactions = []

@app.route('/')
def home():
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username in users and users[username] == password:
            session['username'] = username
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html', username=session['username'], transactions=transactions)

@app.route('/payment', methods=['GET', 'POST'])
def payment():
    if 'username' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        amount = request.form.get('amount')
        card_number = request.form.get('card_number')
        card_name = request.form.get('card_name')
        cvv = request.form.get('cvv')
        
        # Process payment
        transaction = {
            'id': f'TXN{len(transactions) + 1:06d}',
            'amount': amount,
            'card_last4': card_number[-4:] if len(card_number) >= 4 else '****',
            'status': 'Success',
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'user': session['username']
        }
        transactions.append(transaction)
        
        flash(f'Payment of ${amount} processed successfully! Transaction ID: {transaction["id"]}', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('payment.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    flash('Logged out successfully', 'info')
    return redirect(url_for('login'))

if __name__ == "__main__":
    print("=" * 60)
    print("Payment Gateway Application - Starting")
    print("=" * 60)
    print("Application: Secure Payment Gateway")
    print("Version: 1.0.0")
    print("Server running on: http://localhost:5000")
    print("=" * 60)
    print("\nTest Credentials:")
    print("  Username: admin | Password: admin123")
    print("  Username: soham | Password: password123")
    print("  Username: user  | Password: user123")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)

