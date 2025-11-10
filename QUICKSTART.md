# MIXAR Quick Start Guide

## Quick Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Create Environment File

Create a `.env` file in the root directory:

```bash
# Copy the example
cp .env.example .env

# Or create manually with these variables:
APP_NAME=MIXAR
API_PORT=8000
LOG_LEVEL=INFO
```

### 3. Run the Application

#### Command Line Interface

```bash
python src/main.py --config config.yaml --input data/input/ --output data/output/
```

#### API Server

```bash
python src/api/server.py
```

The API will be available at `http://localhost:8000`

### 4. Test the API

```bash
# Health check
curl http://localhost:8000/health

# Process data
curl -X POST http://localhost:8000/api/v1/process \
  -H "Content-Type: application/json" \
  -d '{"input_file": "data/input/sample.csv"}'
```

### 5. Run Tests

```bash
pytest
```

## Docker Setup

### Build and Run

```bash
# Build image
docker build -t mixar:latest .

# Run container
docker run -p 8000:8000 mixar:latest
```

### Using Docker Compose

```bash
docker-compose up -d
```

## Next Steps

1. Read the [README.md](README.md) for detailed documentation
2. Check [REPORT.md](REPORT.md) for project details
3. Review [docs/api.md](docs/api.md) for API documentation
4. See [docs/architecture.md](docs/architecture.md) for architecture details

