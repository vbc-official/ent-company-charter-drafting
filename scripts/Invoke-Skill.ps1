<#
.SYNOPSIS
PowerShell runner for standalone skill repository ent-company-charter-drafting.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ent-company-charter-drafting'
)

$ErrorActionPreference = 'Stop'
$SkillId = '016'
$SkillSlug = 'ent-company-charter-drafting'
$RepoUrl = 'https://github.com/vbc-official/ent-company-charter-drafting.git'

$RequiredInputs = @(
    @{ Field = 'Loại hình & Thông tin cơ bản'; Detail = 'TNHH 1TV, TNHH 2TV hay Công ty Cổ phần; tên, trụ sở, ngành nghề và vốn điều lệ.' },
    @{ Field = 'Cơ cấu quản trị mong muốn'; Detail = 'Số lượng Người đại diện theo pháp luật và phân chia thẩm quyền ký kết giữa các người đại diện.' },
    @{ Field = 'Ngưỡng biểu quyết & Tỷ lệ thông qua'; Detail = 'Tỷ lệ phần trăm thông qua nghị quyết thông thường và nghị quyết trọng yếu (giữ mặc định luật hay nâng ngưỡng bảo vệ cổ đông thiểu số).' },
    @{ Field = 'Điều khoản đặc thù'; Detail = 'Cơ chế họp trực tuyến, ký nghị quyết điện tử, hạn chế chuyển nhượng vốn, chia cổ tức/lợi nhuận và giải quyết tranh chấp.' }
)
$Checklist = @(
    'Bản Điều lệ công ty hoàn chỉnh (phù hợp đúng loại hình TNHH 1TV, TNHH 2TV hoặc Cổ phần).',
    'Bảng tóm tắt các điều khoản tùy biến (thẩm quyền phê duyệt, tỷ lệ biểu quyết, chuyển nhượng vốn).',
    'Hướng dẫn thể thức ký tên, đóng dấu và lưu trữ Điều lệ hợp lệ.',
    'Checklist rà soát định kỳ Điều lệ khi có thay đổi vốn hoặc cơ cấu quản trị.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Soạn thảo Điều lệ công ty chuẩn Luật Doanh nghiệp'
            Category = 'Pháp lý Doanh nghiệp & Đăng ký Kinh doanh'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
