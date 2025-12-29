# 🛒 FreeAI – Django E-Commerce Application

FreeAI is a full-stack Django-based e-commerce application built using **Django, Python, HTML, CSS, and Django REST Framework**.  
The project demonstrates real-world backend development concepts including authentication, cart management, order processing, stock handling, and REST APIs.

---

## 🚀 Features

- 🔐 User Authentication (Login / Logout)
- 🛍️ Product Catalog
- 🛒 Session-based Cart with Quantity Management
- 💳 Checkout Flow (Mock Payment)
- 📦 Order Management & Order History
- 📉 Stock Management
- 🌐 REST APIs using Django REST Framework
- 🎨 Clean, Responsive UI with Pure CSS
- 🔒 Protected Routes using Django Authentication

---

## 🧱 Tech Stack

- **Backend:** Django, Django REST Framework
- **Frontend:** HTML, CSS (No UI frameworks)
- **Database:** SQLite (can be replaced with PostgreSQL)
- **Authentication:** Django Sessions
- **APIs:** RESTful JSON APIs

---

## 📂 Project Structure

Freeyay/
│── shop/
│ ├── models.py
│ ├── views.py
│ ├── urls.py
│ ├── serializers.py
│ ├── templates/
│ └── static/
│
│── Freeyay/
│ ├── settings.py
│ ├── urls.py
│
│── manage.py


---

## 🔧 Installation & Setup

`'bash
git clone https://github.com/<your-username>/freeai-django-ecommerce.git
cd freeai-django-ecommerce
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

🌐 REST API Endpoints
Method	Endpoint	Description
GET	/api/products/	List all products
GET	/api/orders/	View user orders (authenticated)
🧠 What This Project Demonstrates

Real-world Django architecture

Separation of concerns (views, models, templates, APIs)

Session management and authentication

REST API design for future mobile/SPA usage

Clean UI/UX without frontend frameworks

📌 Future Improvements

Payment Gateway Integration (Razorpay / Stripe)

JWT Authentication for APIs

PostgreSQL Database

Deployment on AWS / Render

Mobile App Integration

👨‍💻 Author

Mahesh
Aspiring Backend / Cloud Engineer
Built with focus on clean backend logic and scalable design.


---

Save and exit.

Now commit README:

``bash
git add README.md
git commit -m "Add professional README"
git push

**The End :) **
