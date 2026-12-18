<#
.SYNOPSIS
PowerShell runner for standalone skill repository ent-beneficial-owner-ubo.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ent-beneficial-owner-ubo'
)

$ErrorActionPreference = 'Stop'
$SkillId = '011'
$SkillSlug = 'ent-beneficial-owner-ubo'
$RepoUrl = 'https://github.com/vbc-official/ent-beneficial-owner-ubo.git'

$RequiredInputs = @(
    @{ Field = 'Sơ đồ sở hữu doanh nghiệp'; Detail = 'Danh sách toàn bộ thành viên/cổ đông trực tiếp và sơ đồ chuỗi sở hữu gián tiếp qua các pháp nhân (nếu có).' },
    @{ Field = 'Tỷ lệ vốn góp & Quyền biểu quyết'; Detail = 'Tỷ lệ nắm giữ vốn điều lệ hoặc tỷ lệ cổ phần có quyền biểu quyết của từng cá nhân/tổ chức.' },
    @{ Field = 'Quyền chi phối đặc biệt'; Detail = 'Thông tin về cá nhân có quyền bổ nhiệm, bãi nhiệm đa số thành viên HĐQT, Giám đốc/TGĐ hoặc sửa đổi Điều lệ.' },
    @{ Field = 'Thông tin định danh cá nhân UBO'; Detail = 'Họ tên, ngày sinh, quốc tịch, dân tộc, giới tính, số CCCD/Hộ chiếu, địa chỉ liên lạc và tỷ lệ sở hữu/chi phối.' }
)
$Checklist = @(
    'Sơ đồ phân tích cấu trúc sở hữu trực tiếp - gián tiếp và xác định UBO.',
    'Danh sách Chủ sở hữu hưởng lợi của doanh nghiệp theo mẫu chuẩn.',
    'Thông báo cập nhật thông tin UBO nộp Cơ quan Đăng ký kinh doanh (nếu cập nhật bổ sung).',
    'Checklist lưu trữ hồ sơ UBO tại trụ sở chính phục vụ thanh tra, kiểm tra.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Kê khai thông tin Chủ sở hữu hưởng lợi (UBO)'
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
