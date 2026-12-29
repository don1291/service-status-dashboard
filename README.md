# Containerized Service Status & Latency Monitor

A lightweight, containerized Python Flask dashboard that monitors real-time HTTP endpoint availability and response latency.

## Tech Stack
* **Backend:** Python, Flask, Gunicorn, Requests
* **Frontend:** HTML5, Tailwind CSS, JavaScript (Fetch API)
* **Containerization:** Docker

## Run Locally with Docker
1. Build the Docker image:
   ```bash
   docker build -t service-status-dashboard .
   ```
2. Run the container:
   ```bash
   docker run -d -p 8080:5000 --name my-dashboard service-status-dashboard
   ```
3. Open `http://localhost:8080` in your browser.
