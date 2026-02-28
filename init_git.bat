@echo off
echo Initializing Git repository...
git init
if %errorlevel% neq 0 (
    echo Git is not installed or not in PATH. Please install Git and try again.
    exit /b %errorlevel%
)

echo Configuring user name and email...
git config user.name "sunqing"
git config user.email "1714471773@qq.com"

echo Adding files...
git add .

echo Committing...
git commit -m "Initial commit: Scaffold API automation framework"

echo Done.
pause
