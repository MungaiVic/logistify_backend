FROM python:3.12-alpine3.21
WORKDIR /app

# Install system dependencies needed for your application and adduser
#RUN apk add --no-cache adduser

# Install application dependencies
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy in the source code
COPY . .

# Create a non-root user and switch to it
#RUN adduser -D -u 1000 app
#USER app

# Expose the application port
EXPOSE 8000

# Start the Django application
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

