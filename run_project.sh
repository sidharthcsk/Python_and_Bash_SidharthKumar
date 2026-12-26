#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "=== Grade Checker ==="
printf "95\n" | python3 grade_checker.py

echo
echo "=== Student Grades ==="
printf "1\nSidharth\n88\n2\nSidharth\n92\n3\n4\n" | python3 student_grades.py

echo
echo "=== Write to File ==="
python3 write_to_file.py

echo
echo "=== Read from File ==="
python3 read_from_file.py
