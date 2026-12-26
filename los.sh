#!/bin/bash
set -e
cd "$(dirname "$0")"
python3 regeln.py
firebase deploy --only firestore:rules --project igl-proclubs --non-interactive
echo "REGELN ONLINE"
