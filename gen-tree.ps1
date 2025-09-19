# Define the base project directory (current directory)
$projectRoot = Get-Location

# Define the folder structure relative to project root
$folders = @(
    "grouping_app",
    "grouping_app\rasa_config",
    "grouping_app\templates"
)

# Define the files to create relative to project root
$files = @(
    "grouping_app\rasa_config\config.yml",
    "grouping_app\rasa_config\nlu.yml",
    "grouping_app\templates\index.html",
    "grouping_app\app.py",
    "grouping_app\nlp_processor.py",
    "grouping_app\requirements.txt"
)

# Create folders
foreach ($folder in $folders) {
    $folderPath = Join-Path $projectRoot $folder
    if (-not (Test-Path $folderPath)) {
        New-Item -ItemType Directory -Path $folderPath | Out-Null
        Write-Host "Created directory: $folderPath"
    } else {
        Write-Host "Directory already exists: $folderPath"
    }
}

# Create files
foreach ($file in $files) {
    $filePath = Join-Path $projectRoot $file
    if (-not (Test-Path $filePath)) {
        New-Item -ItemType File -Path $filePath | Out-Null
        Write-Host "Created file: $filePath"
    } else {
        Write-Host "File already exists: $filePath"
    }
}

Write-Host "`nAll directories and files created successfully."
