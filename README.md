# 💰 Personal Finance Management System (Django)

A Django-based Personal Finance Management System that allows users to manage income, expenses, budgets, and view financial reports.  
This project uses **custom session-based authentication** instead of Django’s built-in auth system.

---

## 🚀 Features

### 🔐 Authentication (Custom)
- User registration with validation
- Login & logout using Django sessions
- Password hashing using `set_password`
- Change password functionality
- Session-based user access control

---

### 📊 Dashboard
- Monthly total income
- Monthly total expenses
- Current balance calculation
- Recent transactions
- Budget usage & over-budget warnings
- Category-wise budget progress

---

### 💵 Income Management
- Add income
- View income history
- Monthly income summary
- Categorized income records

---

### 💸 Expense Management
- Add daily expenses
- View all expenses
- Edit existing expenses
- Delete expenses
- Monthly expense summary
- Category-based expense tracking

---

### 📉 Budget Management
- Set or update monthly budgets
- Budget per category
- Auto update existing budgets
- Budget usage percentage
- Over-budget detection

---

### 📈 Reports & Analytics
- Expense by category (Pie Chart)
- Monthly income vs expense (Bar Chart)
- Yearly financial overview
- Visual charts using Chart.js

---

### 👤 User Profile
- View profile details
- Edit phone number & location
- Upload profile image
- Persistent profile per user

---

## 🛠️ Tech Stack

- Backend: Django (Python)
- Database: SQLite
- Frontend: HTML, CSS, JavaScript
- Charts: Chart.js
- Authentication: Custom User Model + Sessions
- ORM: Django ORM with aggregation (`Sum`)

---

## 📂 Project Structure (Simplified)

project/
│
├── app/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/
│   └── static/
│
├── manage.py
└── db.sqlite3

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository
git clone https://github.com/USERNAME/REPO_NAME.git  
cd REPO_NAME

### 2️⃣ Create Virtual Environment
python -m venv venv  
venv\Scripts\activate

### 3️⃣ Install Dependencies
pip install django

### 4️⃣ Apply Migrations
python manage.py makemigrations  
python manage.py migrate

### 5️⃣ Run Server
python manage.py runserver

Open: http://127.0.0.1:8000/

---

## 🧪 Usage
- Register a new user
- Login using credentials
- Add income & expenses
- Set monthly budgets
- View dashboard & reports

---

## 🧠 Learning Outcomes
- Custom authentication using sessions
- Django ORM & aggregations
- CRUD operations
- Budget logic & calculations
- Real-world financial application design
- Chart-based data visualization

---

## 🔮 Future Enhancements
- Django authentication system
- Password reset via email
- Export reports (CSV / PDF)
- REST API using Django REST Framework
- Multi-currency support

---

## 👩‍💻 Author

Athira Ragini  
Python | Django Developer  
Focused on building real-world Django applications
