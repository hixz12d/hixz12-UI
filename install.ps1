# 把本仓库 skills/ 下的所有 Skill 通过目录联接（Junction）安装到本机 Claude Code、Codex/Agents 与 Antigravity。
# 支持 Windows PowerShell 5.1 与 PowerShell 7+，无需管理员权限，可重复运行。
$ErrorActionPreference = 'Stop'

$src = Join-Path $PSScriptRoot 'skills'
$targets = @(
    (Join-Path $HOME '.claude\skills'),
    (Join-Path $HOME '.agents\skills')
)
if (Test-Path (Join-Path $HOME '.gemini')) {
    $targets += (Join-Path $HOME '.gemini\config\skills')
}

foreach ($dst in $targets) {
    New-Item -ItemType Directory -Force -Path $dst | Out-Null
    foreach ($skill in Get-ChildItem -Directory $src) {
        $link = Join-Path $dst $skill.Name
        $item = Get-Item $link -Force -ErrorAction SilentlyContinue
        if ($item) {
            if ($item.LinkType -eq 'Junction' -and ($item.Target -contains $skill.FullName -or $item.Target -eq $skill.FullName)) {
                Write-Host "[已存在] $link -> $($skill.FullName)"
                continue
            }
            if ($item.LinkType) {
                $item.Delete()
            } else {
                Write-Warning "跳过 $link：已存在同名普通目录，请先备份或删除后重试"
                continue
            }
        }
        New-Item -ItemType Junction -Path $link -Target $skill.FullName | Out-Null
        Write-Host "[已安装] $link -> $($skill.FullName)"
    }
}
