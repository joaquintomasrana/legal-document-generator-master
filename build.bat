@echo off
REM ---------------------------------------------------------------------------
REM Builds a standalone Windows executable (dist\LegalDocumentGenerator.exe).
REM Requires PyInstaller:  pip install pyinstaller
REM ---------------------------------------------------------------------------

python -m PyInstaller --noconfirm --clean --onefile --windowed ^
    --name "LegalDocumentGenerator" ^
    --collect-data docx ^
    --collect-data docxtpl ^
    project.py

echo.
echo Done. The executable is at: dist\LegalDocumentGenerator.exe
