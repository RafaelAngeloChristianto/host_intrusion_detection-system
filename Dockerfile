# Use Python 3.11 on Windows Server Core
FROM mcr.microsoft.com/windows/servercore:ltsc2022
FROM python:3.11-windowsservercore-ltsc2022

# Set working directory
WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port for dashboard
EXPOSE 5000

# Set environment variables
ENV PYTHONPATH=/app
ENV FLASK_ENV=production

# Create data directory
RUN mkdir data

# Run the application
CMD ["python", "main.py"]