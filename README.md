Role-Based Authentication System

This is a simple backend project built with Flask that implements secure role-based authentication and authorization using JWT and bcrypt.

Features
	•	User registration with hashed passwords (bcrypt)
	•	Login with JWT token generation
	•	Role-based access control (user, admin)
	•	Protected API routes based on user roles
	•	SQLite database with SQLAlchemy ORM

Setup Instructions
	1.	Clone this repository:

git clone https://github.com/mahsanilyas6l/notes-auth
cd notes-auth
	2.	Create and activate a virtual environment:

On Windows:
python -m venv venv
venv\Scripts\activate

On macOS/Linux:
python3 -m venv venv
source venv/bin/activate
	3.	Install dependencies:

pip install -r requirements.txt
	4.	Run the server:

python run.py

The server will start at: http://127.0.0.1:5000/

API Endpoints
	•	Register: POST /auth/register
JSON body: { “email”, “username”, “password”, “role” }
	•	Login: POST /auth/login
JSON body: { “email”, “password” }
Returns an access token.
	•	Get Profile: GET /users/profile
Requires Bearer Token authorization.
	•	Admin Only Area: GET /users/admin-area
Requires Bearer Token with admin role.

Notes
	•	Passwords are hashed securely using bcrypt.
	•	JWT tokens expire after 1 hour.
	•	Role is stored inside JWT claims for authorization.

⸻
author
muhammad ahsan sheikh
Author

MUHAMMAD AHSAN SHEIKH
