# Data Service

This is the Data Service microservice built using FastAPI. It provides endpoints for managing data-related operations.

## Getting Started

To run the Data Service, follow these steps:

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd fastapi-microservices/data_service
   ```

2. **Set up the environment**:
   Copy the `.env.example` to `.env` and update the environment variables as needed.

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   You can run the application using Uvicorn:
   ```bash
   uvicorn app.main:app --reload
   ```

5. **Access the API**:
   Open your browser and go to `http://localhost:8000/docs` to view the Swagger UI for API documentation.

## API Endpoints

- **Health Check**: `/health`
- **Orders**: `/orders` (stub)
- **Resources**: `/resources` (stub)

## Testing

To run the tests, execute the following command:
```bash
pytest tests/test_main.py
```

## Docker

To build and run the Data Service using Docker, use the following commands:

1. **Build the Docker image**:
   ```bash
   docker build -t data_service .
   ```

2. **Run the Docker container**:
   ```bash
   docker run -d -p 8000:8000 data_service
   ```

## License

This project is licensed under the MIT License. See the LICENSE file for details.