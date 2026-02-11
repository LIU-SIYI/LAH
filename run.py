
from app import create_app

app = create_app()

if __name__ == '__main__':
    print("=" * 50)
    print("LAH Search Engine (Python/Flask)")
    print("=" * 50)
    print(f"Server: http://localhost:5000")
    print("=" * 50)
    
    app.run(host='0.0.0.0', port=5000, debug=True)
