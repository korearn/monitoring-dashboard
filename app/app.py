# app/app.py - VERSIÓN COMPLETA CON MANEJO DE ERRORES
from flask import Flask, jsonify
import random
import time
import threading

try:
    from prometheus_client import generate_latest, Counter, Histogram, Gauge, REGISTRY
    PROMETHEUS_AVAILABLE = True
except ImportError:
    PROMETHEUS_AVAILABLE = False
    print("⚠️  Prometheus client no disponible, ejecutando en modo simple")

app = Flask(__name__)

# Métricas Prometheus (solo si está disponible)
if PROMETHEUS_AVAILABLE:
    REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP Requests', ['method', 'endpoint', 'status'])
    REQUEST_LATENCY = Histogram('http_request_duration_seconds', 'HTTP request latency')
    CPU_USAGE = Gauge('cpu_usage_percent', 'Simulated CPU usage')
    MEMORY_USAGE = Gauge('memory_usage_mb', 'Simulated Memory usage')
    ERROR_COUNT = Counter('http_errors_total', 'Total HTTP Errors', ['endpoint'])

@app.route('/')
def home():
    try:
        if PROMETHEUS_AVAILABLE:
            with REQUEST_LATENCY.time():
                REQUEST_COUNT.labels(method='GET', endpoint='/', status='200').inc()
        
        return jsonify({
            "service": "Monitoring Dashboard",
            "version": "1.0", 
            "status": "running",
            "prometheus": PROMETHEUS_AVAILABLE,
            "endpoints": ["/", "/metrics", "/health", "/api/data", "/api/error-test"]
        })
    except Exception as e:
        if PROMETHEUS_AVAILABLE:
            ERROR_COUNT.labels(endpoint='/').inc()
        return jsonify({"error": str(e)}), 500

@app.route('/health')
def health():
    if PROMETHEUS_AVAILABLE:
        REQUEST_COUNT.labels(method='GET', endpoint='/health', status='200').inc()
    return jsonify({"status": "healthy", "timestamp": time.time()})

@app.route('/metrics')
def metrics():
    try:
        if PROMETHEUS_AVAILABLE:
            REQUEST_COUNT.labels(method='GET', endpoint='/metrics', status='200').inc()
            return generate_latest()
        else:
            return "Prometheus metrics not available\n"
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/data')
def api_data():
    try:
        if PROMETHEUS_AVAILABLE:
            with REQUEST_LATENCY.time():
                # Simular procesamiento
                time.sleep(random.uniform(0.1, 0.5))
                REQUEST_COUNT.labels(method='GET', endpoint='/api/data', status='200').inc()
        
        data = {
            "items": [
                {"id": 1, "name": "Item A", "value": random.randint(1, 100)},
                {"id": 2, "name": "Item B", "value": random.randint(1, 100)},
                {"id": 3, "name": "Item C", "value": random.randint(1, 100)}
            ],
            "timestamp": time.time(),
            "metrics_enabled": PROMETHEUS_AVAILABLE
        }
        return jsonify(data)
    except Exception as e:
        if PROMETHEUS_AVAILABLE:
            ERROR_COUNT.labels(endpoint='/api/data').inc()
        return jsonify({"error": str(e)}), 500

@app.route('/api/error-test')
def error_test():
    """Endpoint para simular errores y probar métricas"""
    try:
        # 30% de probabilidad de error
        if random.random() < 0.3:
            raise Exception("Error simulado para testing")
            
        if PROMETHEUS_AVAILABLE:
            REQUEST_COUNT.labels(method='GET', endpoint='/api/error-test', status='200').inc()
        
        return jsonify({"status": "success", "message": "No error this time"})
    except Exception as e:
        if PROMETHEUS_AVAILABLE:
            REQUEST_COUNT.labels(method='GET', endpoint='/api/error-test', status='500').inc()
            ERROR_COUNT.labels(endpoint='/api/error-test').inc()
        return jsonify({"error": str(e)}), 500

def simulate_system_metrics():
    """Simular métricas del sistema en background"""
    if not PROMETHEUS_AVAILABLE:
        return
        
    while True:
        try:
            # CPU usage entre 10% y 80%
            CPU_USAGE.set(random.uniform(10.0, 80.0))
            # Memory usage entre 100MB y 500MB
            MEMORY_USAGE.set(random.uniform(100.0, 500.0))
            time.sleep(5)
        except Exception as e:
            print(f"Error en métricas del sistema: {e}")
            time.sleep(10)

if __name__ == '__main__':
    print(f"🚀 Starting Monitoring Dashboard...")
    print(f"📊 Prometheus metrics: {PROMETHEUS_AVAILABLE}")
    
    # Iniciar hilo para métricas del sistema
    if PROMETHEUS_AVAILABLE:
        metrics_thread = threading.Thread(target=simulate_system_metrics, daemon=True)
        metrics_thread.start()
        print("✅ System metrics simulation started")
    
    app.run(host='0.0.0.0', port=5000, debug=False)