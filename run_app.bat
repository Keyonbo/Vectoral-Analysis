@echo off
cd /d "C:\Users\filippov\Projects\Vectoral Analysis\Vectoral_Analysis\Scripts"

REM Запускаем App.py и параллельно открываем вкладку в Chrome
start "" "C:\Program Files\Google\Chrome\Application\chrome.exe" http://localhost:8050

"C:\Users\filippov\AppData\Local\Programs\Python\Python313\python.exe" App.py

pause
