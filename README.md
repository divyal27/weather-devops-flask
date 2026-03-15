# Weather DevOps Demo 🌤️

A weather application built with Python Flask, containerized with Docker.

## Tech Stack
- 🐍 Python Flask
- 🐳 Docker
- ☁️ OpenWeather API
- 🔧 Git & GitHub

## How to Run Locally
```bash
python app.py


🐳 How to Run with Docker
docker build -t weather-devops-flask .
docker run -d -p 5000:5000 weather-devops-flask


📁 Project Structure
weather-devops-flask/
├── app.py
├── Dockerfile
├── requirements.txt
└── templates/
    └── index.html


📸 Preview


👨‍💻 Author
Divyal - Aspiring DevOps Engineer

GitHub: @divyal27

🔜 Next Steps
Add GitHub Actions CI/CD pipeline

Deploy to AWS EC2

Add Kubernetes deployment

