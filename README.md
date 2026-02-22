# Task Manager API

A RESTful API built with Flask and MySQL for managing tasks. This project demonstrates backend development skills including database design, CRUD operations, error handling, and API testing.

## 🚀 Technologies Used
- Python
- Flask (RESTful API framework)
- MySQL (Database)
- Postman (API testing)

## 📋 Features
- ✅ Create new tasks
- ✅ Retrieve all tasks
- ✅ Retrieve single task by ID
- ✅ Update tasks (partial updates supported)
- ✅ Delete tasks
- ✅ Error handling and input validation

## 🛠️ Setup Instructions
1. Clone the repository
2. Create virtual environment: `python -m venv venv`
3. Activate it: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Set up MySQL database
6. Configure `.env` file with your database credentials
7. Run: `python app.py`

## 📁 Project Structure
├── app.py # Main application
├── config.py # Configuration settings
├── database.py # Database connection
├── models/
│ └── task.py # Database operations
├── routes/
│ └── task_routes.py # API endpoints
├── requirements.txt # Dependencies
└── .env # Environment variables


## 🔗 API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/tasks/` | Get all tasks |
| GET | `/api/tasks/{id}` | Get single task |
| POST | `/api/tasks/` | Create new task |
| PUT | `/api/tasks/{id}` | Update task |
| DELETE | `/api/tasks/{id}` | Delete task |

## 👨‍💻 Author
GIttechie-111 - https://github.com/Gittechie-111

## 📅 Project Timeline
Built as a personal project to demonstrate backend development skills.
