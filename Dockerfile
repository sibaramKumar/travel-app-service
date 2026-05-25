FROM --platform=linux/amd64 public.ecr.aws/docker/library/python:3.11-slim
WORKDIR /app
COPY app.py .
EXPOSE 8080
CMD ["python", "app.py"]
