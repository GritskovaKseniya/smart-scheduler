up:
	docker-compose up -d

down:
	docker-compose down

logs:
	docker-compose logs -f

test:
	docker-compose exec data_service pytest
	docker-compose exec planner_service pytest
	docker-compose exec predictor_service pytest

fmt:
	docker-compose exec data_service black app
	docker-compose exec planner_service black app
	docker-compose exec predictor_service black app