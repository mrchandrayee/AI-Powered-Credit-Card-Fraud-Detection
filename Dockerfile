FROM python:3.9-slim

WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Train the model when container is built
CMD ["python", "model.py", "&&", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]