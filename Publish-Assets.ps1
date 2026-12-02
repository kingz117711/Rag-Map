[CmdletBinding()]
param([switch]$VerifyOnly)
$ErrorActionPreference = 'Stop'
$repo = 'kingz117711/Rag-Map'
$expectedOrigin = 'https://github.com/kingz117711/Rag-Map.git'
$release = 'map-sources-v2'
function Invoke-Checked {
    param([string]$Program, [string[]]$Arguments)
    & $Program @Arguments
    if ($LASTEXITCODE -ne 0) { throw "$Program failed with exit code $LASTEXITCODE. Publishing stopped." }
}
$oldLocation = Get-Location
$keys = @('GIT_CONFIG_COUNT','GIT_CONFIG_KEY_0','GIT_CONFIG_VALUE_0','GIT_CONFIG_KEY_1','GIT_CONFIG_VALUE_1')
$saved = @{}
foreach ($key in $keys) { $saved[$key] = [Environment]::GetEnvironmentVariable($key, 'Process') }
try {
    Set-Location -LiteralPath $PSScriptRoot
    $env:GIT_CONFIG_COUNT = '2'
    $env:GIT_CONFIG_KEY_0 = 'safe.directory'
    $env:GIT_CONFIG_VALUE_0 = $PSScriptRoot
    $env:GIT_CONFIG_KEY_1 = 'http.sslBackend'
    $env:GIT_CONFIG_VALUE_1 = 'openssl'
    Invoke-Checked 'python' @('scripts/check_release.py')
    $origin = @(Invoke-Checked 'git' @('config','--get','remote.origin.url'))
    if ($origin.Count -ne 1 -or $origin[0].Trim() -notin @($expectedOrigin, $expectedOrigin.Substring(0,$expectedOrigin.Length-4))) {
        throw "Unexpected origin: $($origin -join ', '). Expected $expectedOrigin. No remote was changed."
    }
    $dirty = @(Invoke-Checked 'git' @('status','--porcelain'))
    if ($dirty.Count -gt 0) { throw 'Local source changes are uncommitted. Stop and review them before publishing.' }
    if ($VerifyOnly) { Write-Host 'PASS: packages, Git configuration, exact Rag-Map origin and clean commit.'; exit 0 }
    Invoke-Checked 'gh' @('auth','status')
    Invoke-Checked 'gh' @('repo','view',$repo,'--json','nameWithOwner')
    Invoke-Checked 'git' @('-c','credential.helper=','-c','credential.helper=!gh auth git-credential','push','-u','origin','main')
    $releaseListJson = Invoke-Checked 'gh' @('release','list','--repo',$repo,'--limit','100','--json','tagName')
    $releaseList = @(($releaseListJson -join "`n") | ConvertFrom-Json)
    if (-not @($releaseList | Where-Object { $_.tagName -ceq $release }).Count) {
        Invoke-Checked 'gh' @('release','create',$release,'--repo',$repo,'--target','main','--title','Native map source handoff v2','--notes-file','docs/RELEASE-NOTES.md')
    }
    $remoteJson = Invoke-Checked 'gh' @('release','view',$release,'--repo',$repo,'--json','assets')
    $remoteAssets = @((($remoteJson -join "`n") | ConvertFrom-Json).assets)
    $files = @(Get-ChildItem -LiteralPath 'packages' -Filter '*.zip' -File)
    $files += Get-Item -LiteralPath 'packages/SHA256SUMS.txt'
    foreach ($file in $files) {
        $existing = @($remoteAssets | Where-Object { $_.name -ceq $file.Name })
        if ($existing.Count -gt 0) {
            if ($existing[0].size -ne $file.Length) { throw "Existing release asset size differs: $($file.Name). No file was overwritten." }
            Write-Host "Already uploaded: $($file.Name)"
        } else {
            Invoke-Checked 'gh' @('release','upload',$release,$file.FullName,'--repo',$repo)
        }
    }
    Write-Host "Published: https://github.com/$repo/releases/tag/$release"
} catch {
    Write-Host $_.Exception.Message -ForegroundColor Red
    exit 1
} finally {
    Set-Location -LiteralPath $oldLocation.Path
    foreach ($key in $keys) { [Environment]::SetEnvironmentVariable($key,$saved[$key],'Process') }
}
