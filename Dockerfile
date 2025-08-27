# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set the working directory in the container
WORKDIR /app

# Install curl
RUN apt-get update && apt-get install -y curl

# Download a file from GitHub (replace with your desired URL)
RUN curl -L -o /app/downloaded_file.txt https://raw.githubusercontent.com/google/gemini-hosting-playground/main/time-converter-python/GEMINI.md

# Copy the requirements file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Make port 8080 available to the world outside this container
EXPOSE 8080

# Run the app. Gunicorn is a production-ready WSGI server.
CMD ["gunicorn", "-b", "0.0.0.0:8080", "main:app"]
