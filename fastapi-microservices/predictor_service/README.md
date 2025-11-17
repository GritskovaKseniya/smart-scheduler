# Predictor Service

This is the predictor service of the FastAPI microservices project. It is responsible for making predictions based on input data.

## Getting Started

To run the predictor service, follow these steps:

1. **Clone the repository**:
   ```
   git clone <repository-url>
   cd fastapi-microservices/predictor_service
   ```

2. **Set up the environment**:
   Copy the example environment file and modify it as needed:
   ```
   cp .env.example .env
   ```

3. **Install dependencies**:
   Use pip to install the required packages:
   ```
   pip install -r requirements.txt
   ```

4. **Run the service**:
   You can run the service using Uvicorn:
   ```
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

5. **Access the API**:
   Open your browser and navigate to `http://localhost:8000/docs` to view the Swagger UI for API documentation.

## API Endpoints

The predictor service currently includes the following endpoints:

- **Health Check**: `GET /health`
- **Predict**: `POST /predict` (stub)

## Testing

To run the tests for the predictor service, navigate to the `tests` directory and execute:
```
pytest
```

## Docker

To build and run the predictor service using Docker, use the following commands:

1. **Build the Docker image**:
   ```
   docker build -t predictor_service .
   ```

2. **Run the Docker container**:
   ```
   docker run -d -p 8000:8000 predictor_service
   ```

## License

This project is licensed under the MIT License. See the LICENSE file for details.