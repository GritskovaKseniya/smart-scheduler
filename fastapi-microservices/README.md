# FastAPI Microservices

This project contains three Python microservices built using FastAPI: **data_service**, **planner_service**, and **predictor_service**. Each service is designed to handle specific functionalities and can be run independently or together using Docker Compose.

## Services Overview

### Data Service
- **Purpose**: Manages data-related operations.
- **Endpoints**: Includes routes for orders and resources.
- **Directory**: `data_service/`

### Planner Service
- **Purpose**: Handles planning-related functionalities.
- **Endpoints**: Includes routes for planning operations.
- **Directory**: `planner_service/`

### Predictor Service
- **Purpose**: Provides prediction capabilities.
- **Endpoints**: Includes routes for prediction operations.
- **Directory**: `predictor_service/`

## Getting Started

### Prerequisites
- Python 3.7 or higher
- Docker and Docker Compose (for containerized deployment)

### Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd fastapi-microservices
   ```

2. Install dependencies for each service:
   - For Data Service:
     ```
     cd data_service
     pip install -r requirements.txt
     ```
   - For Planner Service:
     ```
     cd planner_service
     pip install -r requirements.txt
     ```
   - For Predictor Service:
     ```
     cd predictor_service
     pip install -r requirements.txt
     ```

### Running the Services
You can run the services individually or use Docker Compose to run all services together.

#### Using Docker Compose
1. Navigate to the root directory of the project.
2. Run the following command:
   ```
   docker-compose up
   ```

This will start all services and a PostgreSQL database.

### Accessing the API
Once the services are running, you can access the API documentation for each service at:
- Data Service: `http://localhost:8001/docs`
- Planner Service: `http://localhost:8002/docs`
- Predictor Service: `http://localhost:8003/docs`

### Testing
Each service includes a set of tests located in the `tests` directory. You can run the tests using:
```
pytest
```

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.