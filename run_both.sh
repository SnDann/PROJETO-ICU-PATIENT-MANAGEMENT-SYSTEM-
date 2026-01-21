#!/bin/bash
# ICU Patient Management System - Run Both Interfaces (Linux/Mac Shell)
# This script starts both CLI and Web interfaces in separate terminal windows/tabs

echo ""
echo "============================================================"
echo "  ICU Patient Management System - Starting Both Interfaces"
echo "============================================================"
echo ""

# Set default values
export ICU_WEB_PORT=${ICU_WEB_PORT:-5000}
export ICU_DB_FILE=${ICU_DB_FILE:-icu_patients.db}
export ICU_ENVIRONMENT=${ICU_ENVIRONMENT:-development}

# Get script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo "[1/2] Starting CLI Interface..."
echo ""

# Try to use xterm (Linux), otherwise fallback to standard shell
if command -v xterm &> /dev/null; then
    xterm -title "ICU CLI Interface" -e "cd $SCRIPT_DIR && python cli_improved.py" &
elif command -v gnome-terminal &> /dev/null; then
    gnome-terminal --title="ICU CLI Interface" -- bash -c "cd $SCRIPT_DIR && python cli_improved.py; bash"
elif command -v konsole &> /dev/null; then
    konsole --title="ICU CLI Interface" -e "cd $SCRIPT_DIR && python cli_improved.py"
elif [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    open -a Terminal "$SCRIPT_DIR/cli_improved.py"
else
    # Fallback: run in current terminal
    echo "No terminal emulator found. Running CLI in current terminal..."
    cd "$SCRIPT_DIR"
    python cli_improved.py
fi

echo ""
echo "Waiting 2 seconds for CLI to start..."
sleep 2

echo ""
echo "[2/2] Starting Web Interface on port $ICU_WEB_PORT..."
echo ""

# Start Web interface in background
if command -v xterm &> /dev/null; then
    xterm -title "ICU Web Interface" -e "cd $SCRIPT_DIR && ICU_WEB_PORT=$ICU_WEB_PORT python app.py" &
elif command -v gnome-terminal &> /dev/null; then
    gnome-terminal --title="ICU Web Interface" -- bash -c "cd $SCRIPT_DIR && ICU_WEB_PORT=$ICU_WEB_PORT python app.py; bash"
elif command -v konsole &> /dev/null; then
    konsole --title="ICU Web Interface" -e "cd $SCRIPT_DIR && ICU_WEB_PORT=$ICU_WEB_PORT python app.py"
elif [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS - open in new tab if possible
    open -a Terminal "$SCRIPT_DIR/app.py"
else
    # Fallback
    (cd "$SCRIPT_DIR" && ICU_WEB_PORT=$ICU_WEB_PORT python app.py) &
fi

echo ""
echo "============================================================"
echo "  Both interfaces started in separate windows/tabs"
echo ""
echo "  CLI will run in:     ICU CLI Interface window"
echo "  Web will run in:     ICU Web Interface window"
echo "  Web URL:             http://127.0.0.1:$ICU_WEB_PORT"
echo "  Database:            $ICU_DB_FILE"
echo "  Environment:         $ICU_ENVIRONMENT"
echo ""
echo "  Close any window to stop that interface"
echo "============================================================"
echo ""
