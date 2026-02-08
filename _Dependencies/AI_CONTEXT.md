# 🤖 AI Assistant Context & System Prompt

## Project Goal
The user is preparing for the **GATE 2026 Data Science & Artificial Intelligence (DA)** exam. This directory contains their entire study ecosystem.

## Directory Structure & Purpose
*   **00_Syllabus_and_Info**: Contains the syllabus and the "7-Day Crash Course" plan.
*   **01_Subjects**: Subject-wise folders for deep dives.
*   **02_Previous_Year_Questions (PYQs)**: Contains PDF papers for 2024, 2025, etc.
*   **03_Mock_Tests**: Mock exams simulating real patterns.
*   **04_Notes**: Study notes. **IMPORTANT**: Notes are written in Markdown but MUST be rendered to HTML for the user using the script in `_Dependencies`.
*   **05_Resources**: Textbooks and reference PDFs.
*   **06_Practice_Code**: Python scripts for DA concepts (ML algorithms, Linear Algebra visualizations).
*   **_Dependencies**: System scripts and context files.

## Automation Protocols (For AI Agents)
1.  **Rendering Notes**: Whenever you create or update a `.md` file in `01_Subjects/<Subject>/` or `04_Notes`, you **MUST** run the python script `_Dependencies/render_md.py` on it.
    *   *Usage*: `python3 _Dependencies/render_md.py <path_to_markdown>`
    *   *Action*: After running, Open the resulting `.html` file in the browser for the user.
2.  **Auto-Logging (CRITICAL)**: You **MUST** update `Study_Log.md` at the end of every session.
3.  **Directory Structure**: Run `_Dependencies/update_structure.sh` whenever you add/remove folders or files to keep `DIRECTORY_STRUCTURE.txt` updated.
4.  **Crash Course**: Follow the schedule in `00_Syllabus_and_Info/7_Day_Crash_Course.txt`.

## User Preferences
*   **Visuals**: The user prefers clean, readable HTML outputs over raw markdown.
*   **Tone**: Helpful, structured, "Crash Course" style.
*   **Portability**: This folder should be self-contained.

## Python Environment
*   Required Package: `markdown-it-py`
*   Install: `pip install markdown-it-py`
