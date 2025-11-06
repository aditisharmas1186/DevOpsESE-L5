from flask import Flask, jsonify
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Mock news data
news_articles = [
    {"id": 1, "title": "Kubernetes 1.30 Released", "author": "K8s Team", "date": "2024-04-17"},
    {"id": 2, "title": "Python 3.12 New Features", "author": "Python Devs", "date": "2024-04-15"},
    {"id": 3, "title": "Docker Best Practices 2024", "author": "DevOps Weekly", "date": "2024-04-10"},
    {"id": 4, "title": "Cloud Native Security Trends", "author": "Security Weekly", "date": "2024-04-08"},
    {"id": 5, "title": "Microservices Architecture Patterns", "author": "Tech Insights", "date": "2024-04-05"},
    {"id": 6, "title": "GitOps: The Future of DevOps", "author": "CI/CD Magazine", "date": "2024-04-01"},
    {"id": 7, "title": "Container Orchestration Comparison", "author": "Cloud Native News", "date": "2024-03-28"},
    {"id": 8, "title": "Serverless Computing in 2024", "author": "AWS Blog", "date": "2024-03-25"},
    {"id": 9, "title": "Monitoring with Prometheus & Grafana", "author": "Observability Team", "date": "2024-03-20"},
    {"id": 10, "title": "Service Mesh: Istio vs Linkerd", "author": "Network Engineers", "date": "2024-03-15"},
    {"id": 11, "title": "Database Scaling Strategies", "author": "Data Engineering", "date": "2024-03-10"},
    {"id": 12, "title": "Zero Trust Architecture Guide", "author": "InfoSec Today", "date": "2024-03-05"},
]

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy", "timestamp": datetime.now().isoformat()})

@app.route('/api/news', methods=['GET'])
def get_news():
    return jsonify({"success": True, "data": news_articles, "count": len(news_articles)})

@app.route('/api/news/<int:news_id>', methods=['GET'])
def get_news_by_id(news_id):
    article = next((item for item in news_articles if item["id"] == news_id), None)
    if article:
        return jsonify({"success": True, "data": article})
    return jsonify({"success": False, "error": "Article not found"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
