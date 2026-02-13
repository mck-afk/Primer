import sys
from app import create_app

app = create_app()  # use factory

if __name__ == "__main__":
    # Default values
    port = 5050
    use_reloader = True

    if "--port" in sys.argv:
        port_index = sys.argv.index("--port") + 1
        port = int(sys.argv[port_index])

    if "--no-reload" in sys.argv:
        use_reloader = False

    app.run(debug=True, port=port, use_reloader=use_reloader)

