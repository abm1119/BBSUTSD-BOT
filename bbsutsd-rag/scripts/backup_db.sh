#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
mkdir -p data/backups

DEST="data/backups/rag_system_$(date +%F).db"
python3 -c "import sqlite3,sys; src=sqlite3.connect('data/rag_system.db'); dst=sqlite3.connect(sys.argv[1]); src.backup(dst); dst.close(); src.close()" "$DEST"

echo "Backup written to $DEST"
