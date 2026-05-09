#!/bin/bash

# AI-Powered Security Ideas Dashboard - Quick Start Script

echo "🚀 Starting AI-Powered Security Ideas Dashboard..."
echo ""

# Get the directory this script is in
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Check if we can use Python's built-in HTTP server (no dependencies)
echo "📍 Starting simple HTTP server on port 5002..."
echo ""
echo "✨ Dashboard ready!"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🎯 Open your browser to: http://localhost:5002"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📋 Features:"
echo "  • 25 creative security ideas"
echo "  • Search & filter by category"
echo "  • Copy-paste Cursor prompts"
echo "  • Professional cybersecurity dashboard"
echo ""
echo "🎓 Session workflow:"
echo "  1. Pick an idea from the dashboard"
echo "  2. Click 'View Details & Prompt'"
echo "  3. Click 'COPY' button"
echo "  4. Paste into Cursor"
echo "  5. See Claude's security analysis live"
echo ""
echo "💡 Press Ctrl+C to stop the server"
echo ""

python3 -m http.server 5002 --bind 127.0.0.1
