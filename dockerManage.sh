#!/bin/bash

# Ensure the script stops immediately if an individual command fails
set -e

# Shortcut so Docker Compose always loads backend/.env for variable substitution
DC="docker compose --env-file ./backend/.env"

# Help instructions helper function
show_usage() {
    echo "Usage: $0 {up|down|build|migrate|makemigrations|shell|attach|detach|logs}"
    echo "Options for logs:"
    echo "  $0 logs       - Show recent container logs"
    echo "  $0 logs -f    - Stream/follow container logs in real-time"
    exit 1
}

# Check if an argument was passed
if [ -z "$1" ]; then
    show_usage
fi

case "$1" in
  up)
    echo "🚀 Starting development servers in the background..."
    $DC up -d
    echo "✨ Containers are running. Use '$0 logs -f' to view output."
    ;;
  down)
    echo "🛑 Stopping and removing project containers..."
    $DC down -v
    ;;
  build)
    echo "🔄 Rebuilding containers completely from scratch (clearing cache)..."
    $DC build --no-cache
    ;;
  migrate)
    echo "📦 Running Django database migrations..."
    $DC exec backend python manage.py migrate
    ;;
  makemigrations)
    echo "📝 Generating Django database migrations..."
    $DC exec backend python manage.py makemigrations
    ;;
  shell)
    echo "🐍 Opening Django interactive shell..."
    $DC exec backend python manage.py shell
    ;;
  attach)
    echo "🔌 Attaching Pico board..."
    usbipd.exe attach --wsl --busid 2-4
    ;;
  detach)
    echo "🔌 Detaching Pico board..."
    sudo usbip detach -p 00
    ;;
  gitDiff)
    echo "Showing files needing commit"
    git ls-files --others --exclude-standard
    ;;
  logs)
    # Check if user passed the streaming '-f' flag as the second argument
    if [ "$2" = "-f" ]; then
        echo "📺 Streaming real-time telemetry and server logs (Ctrl+C to exit)..."
        $DC logs -f
    else
        echo "📄 Displaying recent container logs..."
        $DC logs
    fi
    ;;
  *)
    show_usage
    ;;
esac
