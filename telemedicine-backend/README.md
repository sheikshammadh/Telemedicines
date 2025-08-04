# Telemedicine Backend Service

This project is a simplified Telemedicine backend service built using FastAPI. It provides a RESTful API for managing users, doctors, patients, and appointments, along with real-time status updates for doctors.

## Features

- User registration and login with JWT authentication
- Role-based access for Doctors and Patients
- CRUD operations for Doctors and Patients
- Appointment creation and listing per user
- WebSocket endpoint for real-time doctor status updates
- API documentation available via Swagger UI

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- JWT for authentication
- WebSockets for real-time communication

## Project Structure

```
telemedicine-backend
├── app
│   ├── main.py                # Entry point of the application
│   ├── models                  # Database models
│   ├── schemas                 # Pydantic schemas for data validation
│   ├── crud                    # CRUD operations
│   ├── api                     # API routes
│   ├── core                    # Core components (config, security, database)
│   └── tests                   # Unit tests
├── requirements.txt            # Project dependencies
├── Dockerfile                  # Docker configuration
├── README.md                   # Project documentation
└── alembic                     # Database migrations
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd telemedicine-backend
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies:**
   ```
   pip install -r requirements.txt
   ```

4. **Set up the database:**
   - Ensure you have PostgreSQL installed and running.
   - Create a database for the application.
   - Update the database connection settings in `app/core/config.py`.

5. **Run the application:**
   ```
   uvicorn app.main:app --reload
   ```

6. **Access the API documentation:**
   - Open your browser and navigate to `http://localhost:8000/docs` to view the Swagger UI.

## Running with Docker (Optional)

1. **Build the Docker image:**
   ```
   docker build -t telemedicine-backend .
   ```

2. **Run the Docker container:**
   ```
   docker run -d -p 8000:8000 telemedicine-backend
   ```

## API Usage

Refer to the API documentation at `/docs` for detailed information on available endpoints and their usage.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.