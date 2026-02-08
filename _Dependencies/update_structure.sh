#!/bin/bash

# Define the root directory (parent of _Dependencies)
ROOT_DIR="$(dirname "$(dirname "$(realpath "$0")")")"
OUTPUT_FILE="$ROOT_DIR/DIRECTORY_STRUCTURE.txt"

# Header
echo "GATE 2026 Directory Structure" > "$OUTPUT_FILE"
echo "Generated on: $(date)" >> "$OUTPUT_FILE"
echo "---------------------------------" >> "$OUTPUT_FILE"

# Generate tree structure
# - -I ignores the .git folder and other common hidden patterns if needed
# - --dirsfirst lists directories before files
# - -F appends a slash to directories
if command -v tree &> /dev/null; then
    tree "$ROOT_DIR" -I '.git|__pycache__|*.html' --dirsfirst -F --noreport >> "$OUTPUT_FILE"
else
    # Fallback if 'tree' is not installed: use find and sed
    cd "$ROOT_DIR" && find . -maxdepth 3 -not -path '*/.*' | sort | sed 's/[^/]*\//|-- /g;s/|-- |-- /|   |-- /;s/|-- |   |-- /|   |   |-- /' >> "$OUTPUT_FILE"
fi

echo "---------------------------------" >> "$OUTPUT_FILE"
echo "Structure updated in $OUTPUT_FILE"
