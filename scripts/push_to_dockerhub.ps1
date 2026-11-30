param([Parameter(Mandatory=$false)][string]$DockerHubUser)
if (-not $DockerHubUser) {
    Write-Host 'Docker Hub username is required.'
    exit 1
}
$images = @('threat-intel-ollama','threat-intel-backend','threat-intel-frontend','threat-intel-labs')
foreach ($image in $images) {
    docker tag $image:latest "$DockerHubUser/${image}:latest"
    docker tag $image:latest "$DockerHubUser/${image}:v1.0"
    docker push "$DockerHubUser/${image}:latest"
    docker push "$DockerHubUser/${image}:v1.0"
}
