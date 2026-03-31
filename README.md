# Payment Gateway Application - DevOps ESE Lab 5

A secure Flask-based payment gateway application with Jenkins CI/CD integration.

## 🚀 Features
- **User Authentication**: Secure login system with session management
- **Payment Processing**: Mock payment gateway for testing transactions
- **Transaction History**: View all processed payments in the dashboard
- **Responsive UI**: Modern, user-friendly interface
- **Jenkins Integration**: Automated CI/CD pipeline with multi-branch support

## 📸 Application Screenshots

### Login Page
![Login Page](screenshots/image1.png)

### Payment Processing
![Payment Gateway](screenshots/image2.png)

### Dashboard
![Dashboard](screenshots/image3.png)

## 🛠️ Technologies Used
- **Backend**: Flask (Python)
- **Frontend**: HTML, CSS, JavaScript
- **CI/CD**: Jenkins Pipeline
- **Version Control**: Git

## 📋 Prerequisites
- Python 3.x
- Flask 3.0.0
- Werkzeug 3.0.1

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone <repository-url>
cd DevOpsESE-L5
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the application
```bash
python app.py
```

### 4. Access the application
Open your browser and navigate to: `http://localhost:5000`

## 🔑 Test Credentials
- **Username**: `admin` | **Password**: `admin123`
- **Username**: `soham` | **Password**: `password123`
- **Username**: `user` | **Password**: `user123`

## 💳 Test Card Details
You can use any card number for testing. Example: `4111 1111 1111 1111`

## 🔄 Jenkins Pipeline
This project includes a comprehensive Jenkinsfile that:
- Builds the application
- Runs tests
- Deploys to different environments
- Supports multi-branch pipeline configuration

## 📁 Project Structure
```
DevOpsESE-L5/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── Jenkinsfile           # Jenkins pipeline configuration
├── templates/            # HTML templates
│   ├── login.html
│   ├── dashboard.html
│   └── payment.html
└── README.md            # Project documentation
```

## 👨‍💻 Author
Soham - DevOps ESE Lab 5 Project
