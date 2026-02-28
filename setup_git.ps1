$gitPath = "C:\Program Files\Git\cmd\git.exe"

if (-not (Test-Path $gitPath)) {
    Write-Host "Git not found at default location. Please restart Trae or add Git to PATH manually."
    exit 1
}

Write-Host "Initializing Git repository..."
& $gitPath init

Write-Host "Configuring user..."
& $gitPath config user.name "sunqing"
& $gitPath config user.email "1714471773@qq.com"

Write-Host "Adding files..."
& $gitPath add .

Write-Host "Committing initial files..."
& $gitPath commit -m "Initial commit: Scaffold API automation framework"

Write-Host "Checking for SSH keys..."
$sshDir = "$env:USERPROFILE\.ssh"
# Ensure .ssh directory exists
if (-not (Test-Path $sshDir)) {
    Write-Host "Creating .ssh directory..."
    New-Item -ItemType Directory -Force -Path $sshDir | Out-Null
}

$sshKey = "$sshDir\id_rsa"
# Use forward slashes for ssh-keygen compatibility
$sshKeyPosix = $sshKey.Replace('\', '/')

if (-not (Test-Path $sshKey)) {
    Write-Host "Generating SSH key..."
    
    $sshKeygen = "C:\Program Files\Git\usr\bin\ssh-keygen.exe"
    if (Test-Path $sshKeygen) {
        # Use Start-Process to handle arguments correctly
        # Note: We use the POSIX path style for the key file
        $proc = Start-Process -FilePath $sshKeygen -ArgumentList "-t", "rsa", "-b", "4096", "-C", "1714471773@qq.com", "-f", $sshKeyPosix, "-N", '""' -NoNewWindow -Wait -PassThru
        
        if ($proc.ExitCode -eq 0) {
            Write-Host "SSH key generated at $sshKey"
        } else {
            Write-Host "ssh-keygen failed with exit code $($proc.ExitCode)"
        }
    } else {
        Write-Host "ssh-keygen not found at $sshKeygen. Please generate SSH keys manually."
    }
} else {
    Write-Host "SSH key already exists at $sshKey"
}

Write-Host "--------------------------------------------------"
Write-Host "Your public SSH key is:"
if (Test-Path "$sshKey.pub") {
    Get-Content "$sshKey.pub"
} else {
    Write-Host "Public key file not found."
}
Write-Host "--------------------------------------------------"
Write-Host "Please add this key to your Git provider (GitHub/GitLab/Gitee)."
Write-Host "Then run: git remote add origin <your-repo-url>"
Write-Host "And: git push -u origin master"
