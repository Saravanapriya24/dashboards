# IT Dashboard - Full Stack Application

A comprehensive IT department management system with student, faculty, events, achievements, and programs management.

## Tech Stack

- **Frontend**: HTML, CSS, JavaScript
- **Backend**: Python Flask
- **Database**: MySQL
- **ORM/Connector**: PyMySQL
- **Authentication**: Session-based login
- **File Handling**: Excel upload (.xlsx) and PDF export
- **API Type**: REST APIs (JSON)

## Features

- ✅ User authentication with session management
- ✅ Student management (CRUD operations)
- ✅ Faculty management (CRUD operations)
- ✅ Events management (CRUD operations)
- ✅ Programs management (CRUD operations)
- ✅ Achievements management (CRUD operations)
- ✅ Excel upload functionality for bulk data import
- ✅ PDF export functionality for data reports
- ✅ Responsive web interface

## Prerequisites

- Python 3.7+
- MySQL Server
- pip (Python package manager)

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd itdashboard
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

On Windows:
```bash
venv\Scripts\activate
```

On macOS/Linux:
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Database

1. Update the database configuration in `backend/config.py` if needed:
   ```python
   DATABASE_CONFIG = {
       "host": "localhost",
       "user": "root",
       "password": os.getenv("DB_PASSWORD", ""),  # Set your MySQL password
       "database": "itdashboard",
       "port": 3306
   }
   ```

2. Set up your MySQL password in the `.env` file in the `backend` directory:
   ```
   DB_PASSWORD=your_mysql_password_here
   SECRET_KEY=your_secret_key_here_for_session_management
   DEBUG=True
   ```

### 5. Create Database Tables

Run the SQL schema to create tables:

```bash
mysql -u root -p < database/schema.sql
```

### 6. Run the Application

```bash
python run.py
```

The application will be available at `http://localhost:5000`

## API Endpoints

### Authentication
- `POST /api/login` - User login
- `POST /api/logout` - User logout
- `GET /api/session` - Check session status
- `POST /api/register` - User registration

### Students
- `GET /api/students` - Get all students
- `POST /api/students` - Create a student
- `GET /api/students/{id}` - Get a specific student
- `PUT /api/students/{id}` - Update a student
- `DELETE /api/students/{id}` - Delete a student

### Faculty
- `GET /api/faculty` - Get all faculty
- `POST /api/faculty` - Create a faculty
- `GET /api/faculty/{id}` - Get a specific faculty
- `PUT /api/faculty/{id}` - Update a faculty
- `DELETE /api/faculty/{id}` - Delete a faculty

### Events
- `GET /api/events` - Get all events
- `POST /api/events` - Create an event
- `GET /api/events/{id}` - Get a specific event
- `PUT /api/events/{id}` - Update an event
- `DELETE /api/events/{id}` - Delete an event

### Programs
- `GET /api/programs` - Get all programs
- `POST /api/programs` - Create a program
- `GET /api/programs/{id}` - Get a specific program
- `PUT /api/programs/{id}` - Update a program
- `DELETE /api/programs/{id}` - Delete a program

### Achievements
- `GET /api/achievements` - Get all achievements
- `POST /api/achievements` - Create an achievement
- `GET /api/achievements/{id}` - Get a specific achievement
- `PUT /api/achievements/{id}` - Update an achievement
- `DELETE /api/achievements/{id}` - Delete an achievement

### File Operations
- `POST /api/upload/students` - Upload students from Excel
- `GET /api/export/students` - Export students to PDF
- `GET /api/export/faculty` - Export faculty to PDF
- `GET /api/export/achievements` - Export achievements to PDF
- `GET /api/export/events` - Export events to PDF

## Default Login Credentials

- **Email**: `admin@gmail.com`
- **Username**: `admin`
- **Password**: `admin123`

## Frontend Pages

- `index.html` - Home page
- `login.html` - Login page
- `dashboard.html` - Main dashboard
- `students.html` - Student management
- `faculty.html` - Faculty management
- `events.html` - Events management
- `achievements.html` - Achievements management
- `programs.html` - Programs management
- And more...

## Troubleshooting

1. **Database Connection Issues**:
   - Ensure MySQL server is running
   - Verify database credentials in `backend/config.py`
   - Check that the database `itdashboard` exists

2. **API Not Responding**:
   - Check if the Flask server is running on port 5000
   - Verify that CORS is properly configured

3. **File Upload Issues**:
   - Ensure the `uploads` directory exists
   - Check file size limits in the configuration

## Project Structure

```
itdashboard/
├── backend/
│   ├── routes/          # API route definitions
│   ├── app.py          # Main Flask application
│   ├── config.py       # Configuration settings
│   ├── db.py           # Database connection
│   └── utils.py        # Utility functions
├── frontend/           # HTML, CSS, JavaScript files
├── database/
│   └── schema.sql      # Database schema
├── uploads/            # File uploads directory
├── requirements.txt    # Python dependencies
├── run.py             # Application entry point
└── README.md
```

## Security Notes

- Change the default admin credentials after first login
- Update the secret key in the environment variables
- Use HTTPS in production
- Validate and sanitize all user inputs

## License

This project is for educational purposes. Customize as needed for your requirements.