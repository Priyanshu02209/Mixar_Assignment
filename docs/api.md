# MIXAR API Documentation

## Overview

The MIXAR API provides RESTful endpoints for data processing operations.

## Base URL

```
http://localhost:8000
```

## Authentication

Currently, the API does not require authentication. For production use, implement authentication.

## Endpoints

### Health Check

**GET** `/health`

Check the health status of the API.

**Response:**
```json
{
  "status": "healthy",
  "service": "MIXAR"
}
```

### Process Data

**POST** `/api/v1/process`

Process a data file.

**Request Body:**
```json
{
  "input_file": "data/input/sample.csv",
  "output_dir": "data/output"
}
```

**Response:**
```json
{
  "job_id": "job_123",
  "status": "completed",
  "message": "Processed 1000 records"
}
```

### Get Status

**GET** `/api/v1/status/{job_id}`

Get the status of a processing job.

**Response:**
```json
{
  "job_id": "job_123",
  "status": "completed",
  "progress": 100
}
```

### Get Results

**GET** `/api/v1/results/{job_id}`

Get the results of a processing job.

**Response:**
```json
{
  "job_id": "job_123",
  "results": "data/output/processed_data.csv"
}
```

## Error Responses

All errors follow this format:

```json
{
  "detail": "Error message"
}
```

## Status Codes

- `200 OK` - Request successful
- `400 Bad Request` - Invalid request
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

