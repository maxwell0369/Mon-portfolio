#!/usr/bin/env bash
set -e

ROOT="$(cd "$(dirname "$0")" && pwd)"
VENV="$ROOT/venv"
PIDFILE="$ROOT/.flask.pid"
LOG="$ROOT/flask.log"

case "${1:-start}" in
  start)
    if [ -f "$PIDFILE" ] && kill -0 "$(cat "$PIDFILE")" 2>/dev/null; then
      echo "Serveur déjà démarré (PID $(cat $PIDFILE))"
      exit 1
    fi
    if [ -d "$VENV" ]; then
      . "$VENV/bin/activate"
    fi
    nohup python3 "$ROOT/app.py" > "$LOG" 2>&1 &
    echo $! > "$PIDFILE"
    echo "Démarré (PID $(cat $PIDFILE))"
    ;;
  stop)
    if [ ! -f "$PIDFILE" ]; then
      echo "Aucun PID trouvé."
      exit 1
    fi
    PID=$(cat "$PIDFILE")
    if kill "$PID" 2>/dev/null; then
      rm -f "$PIDFILE"
      echo "Arrêté (PID $PID)"
    else
      echo "Impossible de tuer PID $PID"
      exit 1
    fi
    ;;
  status)
    if [ -f "$PIDFILE" ] && kill -0 "$(cat "$PIDFILE")" 2>/dev/null; then
      echo "En cours (PID $(cat $PIDFILE))"
      exit 0
    else
      echo "Arrêté"
      exit 1
    fi
    ;;
  log)
    tail -f "$LOG"
    ;;
  *)
    echo "Usage: $0 {start|stop|status|log}"
    exit 2
    ;;
esac
