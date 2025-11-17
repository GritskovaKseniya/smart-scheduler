# Planner Service

This directory contains the implementation of the Planner Service, which is a microservice built using FastAPI. The Planner Service is responsible for managing planning-related functionalities.

## Project Structure

- `app/`: Contains the main application code.
  - `main.py`: Initializes the FastAPI application and sets up the health check endpoint.
  - `api/`: Contains the API routes for the service.
    - `routes.py`: Defines the routes for the planner service.
  - `models.py`: Contains the data models used in the planner service.
  - `schemas.py`: Defines the Pydantic schemas for request and response validation.
  - `services/`: Contains service-related logic.
  - `core/`: Contains configuration settings for the planner service.

- `tests/`: Contains tests for the main application logic.
- `Dockerfile`: Instructions for building a Docker image for the planner service using Uvicorn.
- `requirements.txt`: Lists the dependencies for the planner service.
- `.env.example`: Provides an example environment configuration.

## Getting Started

To run the Planner Service, follow these steps:

1. **Clone the repository**:
   ```
   git clone <repository-url>
   cd planner_service
   ```

2. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

4. **Access the API documentation**:
   Open your browser and go to `http://localhost:8000/docs` to view the Swagger UI.

## Testing

To run the tests for the Planner Service, execute the following command:
```
pytest tests/
```

## Docker

To build and run the Planner Service using Docker, use the following commands:

1. **Build the Docker image**:
   ```
   docker build -t planner_service .
   ```

2. **Run the Docker container**:
   ```
   docker run -d -p 8000:8000 planner_service
   ```

## License

This project is licensed under the MIT License. See the LICENSE file for details.