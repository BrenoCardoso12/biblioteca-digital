# Baixa o Maven se nao estiver presente e roda o Spring Boot
$MVN_VERSION = "3.9.6"
$MVN_DIR     = "$PSScriptRoot\.mvn\apache-maven-$MVN_VERSION"
$MVN_ZIP     = "$PSScriptRoot\.mvn\maven.zip"
$MVN_EXE     = "$MVN_DIR\bin\mvn.cmd"

if (-not (Test-Path $MVN_EXE)) {
    Write-Host "Baixando Apache Maven $MVN_VERSION..." -ForegroundColor Cyan
    $url = "https://archive.apache.org/dist/maven/maven-3/$MVN_VERSION/binaries/apache-maven-$MVN_VERSION-bin.zip"
    Invoke-WebRequest -Uri $url -OutFile $MVN_ZIP -UseBasicParsing
    Write-Host "Extraindo..." -ForegroundColor Cyan
    Expand-Archive -Path $MVN_ZIP -DestinationPath "$PSScriptRoot\.mvn" -Force
    Remove-Item $MVN_ZIP
    Write-Host "Maven pronto!" -ForegroundColor Green
}

Write-Host "Iniciando backend Spring Boot..." -ForegroundColor Green
& $MVN_EXE "-f" "$PSScriptRoot\pom.xml" "spring-boot:run"
