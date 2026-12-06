# IT Helpdesk & Ticket Management System

A backend application developed using **Python, FastAPI, MySQL, and SQLAlchemy** to manage IT support tickets, user information, ticket assignments, and communication through comments.

## 🚀 Project Overview

The IT Helpdesk & Ticket Management System provides REST APIs for managing IT support operations within an organization.

Users can create support tickets, agents can be assigned to handle tickets, ticket statuses can be updated, and users can communicate through comments.

## 🛠️ Technologies Used

- **Python** – Backend programming
- **FastAPI** – REST API development
- **MySQL** – Relational database
- **SQLAlchemy ORM** – Database operations and table management
- **Pydantic** – Request data validation
- **PyMySQL** – MySQL database connectivity
- **Uvicorn** – ASGI server

## ✨ Features

### 1. User Management
- Create users
- Retrieve user details
- Update user information
- Delete users
- Store user roles

### 2. Ticket Management
- Create support tickets
- Retrieve ticket information
- Update ticket details
- Assign tickets to agents
- Filter tickets by user, status, or assigned agent
- Update ticket status

### 3. Comments Management
- Add comments to tickets
- Retrieve comments
- Associate comments with users and tickets

## 🗄️ Database Design

The application uses three main relational database tables.

| Table | Description |
|---|---|
| Users | Stores user information and roles |
| Tickets | Stores support ticket details, status and assignments |
| Comments | Stores comments associated with tickets and users |

### Database Relationships

- One user can create multiple tickets.
- A ticket can be assigned to a user acting as an agent.
- One ticket can have multiple comments.
- Each comment is associated with a user and a ticket.

## 📁 Project Structure

```text
IT_HELPDESK_BACKEND_DEV_PROJECT/
│
├── routes/
│   ├── users.py
│   ├── tickets.py
│   └── comments.py
│
├── Models.py
├── database.py
├── dependencies.py
├── main.py
├── req.txt
└── README.md
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/ajaykumar-chinthala/IT_HELPDESK_BACKEND_DEV_PROJECT.git
```

### Step 2: Navigate to the Project Directory

```bash
cd IT_HELPDESK_BACKEND_DEV_PROJECT
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r req.txt
```

### Step 5: Configure MySQL

1. Install and start MySQL.
2. Create a database named `helpdesk`.
3. Configure your database connection using your local MySQL credentials.
4. Keep credentials in environment variables rather than committing them to GitHub.

### Step 6: Run the Application

```bash
uvicorn main:app --reload
```

The application will run at:

```text
http://127.0.0.1:8000
```

## 📖 API Documentation

FastAPI provides interactive API documentation.

**Swagger UI:**

http://127.0.0.1:8000/docs

**ReDoc:**

http://127.0.0.1:8000/redoc

Use Swagger UI to explore and test the available API endpoints.

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Building REST APIs using FastAPI
- Implementing CRUD operations
- Designing relational database tables
- Working with SQLAlchemy ORM
- Establishing foreign-key relationships
- Validating request data using Pydantic
- Managing database sessions
- Organizing APIs using FastAPI routers

## 🤝 Open for Collaboration

Feel free to use this project however you like!

If you want to build a frontend for it using **React, Angular, HTML/CSS/JavaScript, or any other technology**, you can use this backend API as your starting point.

## 👨‍💻 Author

**Ajay Kumar**

GitHub: [ajaykumar-chinthala](https://github.com/ajaykumar-chinthala)

---

⭐ If you find this project useful, feel free to star the repository!
