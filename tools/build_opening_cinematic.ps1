$ErrorActionPreference = "Stop"

$ffmpeg = "C:\Users\user\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg.Essentials_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1.1-essentials_build\bin\ffmpeg.exe"
$root = Split-Path -Parent $PSScriptRoot
$img = Join-Path $root "game\images\tower_defence\opening"
$movies = Join-Path $root "game\movies\td"
$audio = Join-Path $root "game\audio\td"

if (-not (Test-Path -LiteralPath $ffmpeg)) {
    throw "FFmpeg was not found at $ffmpeg"
}

New-Item -ItemType Directory -Path $movies -Force | Out-Null

$inputs = @(
    "-loop", "1", "-framerate", "24", "-t", "4", "-i", (Join-Path $img "01_meadow_memory.png"),
    "-i", (Join-Path $movies "opening_source_meadow.mp4"),
    "-i", (Join-Path $movies "opening_source_strategy_v2.mp4"),
    "-loop", "1", "-framerate", "24", "-t", "4", "-i", (Join-Path $img "02_imperial_war_council.png"),
    "-loop", "1", "-framerate", "24", "-t", "4", "-i", (Join-Path $img "03_emperor_counterattack.png"),
    "-i", (Join-Path $movies "opening_source_battle.mp4"),
    "-loop", "1", "-framerate", "24", "-t", "4", "-i", (Join-Path $img "04_poison_arrow.png"),
    "-i", (Join-Path $movies "opening_source_escape_v2.mp4"),
    "-loop", "1", "-framerate", "24", "-t", "4", "-i", (Join-Path $img "06_deathbed_token.png"),
    "-loop", "1", "-framerate", "24", "-t", "5", "-i", (Join-Path $root "game\images\tower_defence\story\all_factions_watch_v1.png"),
    "-i", (Join-Path $movies "opening_source_vigil_v2.mp4"),
    "-i", (Join-Path $movies "opening_source_resolve.mp4"),
    "-loop", "1", "-framerate", "24", "-t", "4", "-i", (Join-Path $img "08_training_at_dawn.png"),
    "-loop", "1", "-framerate", "24", "-t", "5", "-i", (Join-Path $img "09_final_screen_slash.png"),
    "-i", (Join-Path $audio "opening_cinematic_score.m4a"),
    "-i", (Join-Path $audio "story_thunder.wav"),
    "-i", (Join-Path $audio "sfx_cc0\glass_breaking.wav"),
    "-loop", "1", "-framerate", "24", "-t", "118.97", "-i", (Join-Path $img "opening_corner_emblem_v2.png")
)

$stillCenter = "scale=1408:792:force_original_aspect_ratio=increase,crop=1408:792,zoompan=z='min(zoom+0.00045,1.065)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1280x720:fps=24,setsar=1"
$stillLeft = "scale=1408:792:force_original_aspect_ratio=increase,crop=1408:792,zoompan=z='min(zoom+0.00040,1.060)':x='(iw-iw/zoom)*0.28':y='ih/2-(ih/zoom/2)':d=1:s=1280x720:fps=24,setsar=1"
$stillRight = "scale=1408:792:force_original_aspect_ratio=increase,crop=1408:792,zoompan=z='min(zoom+0.00040,1.060)':x='(iw-iw/zoom)*0.72':y='ih/2-(ih/zoom/2)':d=1:s=1280x720:fps=24,setsar=1"

$filter = @"
[0:v]$stillLeft,fade=t=in:st=0:d=0.8[v0];
[1:v]trim=start=0:end=10,setpts=PTS-STARTPTS,scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,fps=24,setsar=1[v1];
[2:v]trim=start=0:end=10,setpts=PTS-STARTPTS,scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,fps=24,setsar=1[v2];
[3:v]$stillCenter[v3];
[4:v]$stillRight[v4];
[5:v]trim=start=0:end=10,setpts=PTS-STARTPTS,scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,fps=24,setsar=1[v5];
[6:v]$stillLeft[v6];
[7:v]trim=start=0:end=27.625,setpts=PTS-STARTPTS,scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,fps=24,setsar=1[v7];
[8:v]$stillCenter[v8];
[9:v]$stillCenter[v9];
[10:v]trim=start=0:end=17.344,setpts=PTS-STARTPTS,scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,fps=24,setsar=1[v10];
[11:v]trim=start=0:end=10,setpts=PTS-STARTPTS,scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,fps=24,setsar=1[v11];
[12:v]$stillCenter[v12];
[13:v]scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,fps=24,setsar=1[v13];
[v0][v1][v2][v3][v4][v5][v6][v7][v8][v9][v10][v12][v11][v13]concat=n=14:v=1:a=0[base];
[17:v]scale=104:104:force_original_aspect_ratio=decrease,format=rgba,colorchannelmixer=aa=0.98[emblem];
[base][emblem]overlay=x=W-w-77:y=H-h-77:enable='between(t,4,24)+between(t,32,42)+between(t,46,73.625)+between(t,82.625,99.969)+between(t,103.969,113.969)':shortest=1,format=yuv420p[v];
[14:a]atrim=start=0:end=113.969,asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,volume=0.82,afade=t=in:st=0:d=2,afade=t=out:st=113.129:d=0.84[music];
[15:a]adelay=24000|24000,volume=0.85[thunder];
[16:a]atrim=start=0:end=1.75,asetpts=PTS-STARTPTS,adelay=111969|111969,volume=1.25[glass];
[music][thunder][glass]amix=inputs=3:duration=longest:normalize=0,atrim=end=113.969,alimiter=limit=0.95,apad=pad_dur=5,atrim=end=118.969[a]
"@ -replace "`r?`n", ""

$mp4 = Join-Path $movies "opening_cinematic.mp4"
$args = @("-y") + $inputs + @(
    "-filter_complex", $filter,
    "-map", "[v]", "-map", "[a]",
    "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-profile:v", "high",
    "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
    "-movflags", "+faststart", "-shortest", $mp4
)
& $ffmpeg @args
if ($LASTEXITCODE -ne 0) { throw "Opening cinematic encode failed with exit code $LASTEXITCODE" }

$finisherFilter = @"
[0:v]scale=1408:792:force_original_aspect_ratio=increase,crop=1408:792,zoompan=z='min(zoom+0.0011,1.07)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1280x720:fps=24,fade=t=in:st=0:d=0.12,fade=t=out:st=1.55:d=0.45,format=yuv420p[v];
[1:a]atrim=start=0:end=1.75,asetpts=PTS-STARTPTS,adelay=100|100,volume=1.25,apad=pad_dur=2,atrim=duration=2,alimiter=limit=0.95[a]
"@ -replace "`r?`n", ""
$finisher = Join-Path $movies "opening_skip_finisher.mp4"
& $ffmpeg -y -loop 1 -framerate 24 -t 2 -i (Join-Path $img "09_final_screen_slash.png") -i (Join-Path $audio "sfx_cc0\glass_breaking.wav") `
    -filter_complex $finisherFilter -map "[v]" -map "[a]" -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 192k -movflags +faststart -shortest $finisher
if ($LASTEXITCODE -ne 0) { throw "Opening skip finisher encode failed with exit code $LASTEXITCODE" }

$webm = Join-Path $movies "opening_cinematic.webm"
& $ffmpeg -y -i $mp4 -c:v libvpx-vp9 -crf 30 -b:v 0 -deadline good -cpu-used 3 -row-mt 1 -c:a libopus -b:a 160k $webm
if ($LASTEXITCODE -ne 0) { throw "Opening cinematic WebM encode failed with exit code $LASTEXITCODE" }

$finisherWebm = Join-Path $movies "opening_skip_finisher.webm"
& $ffmpeg -y -i $finisher -c:v libvpx-vp9 -crf 28 -b:v 0 -deadline good -cpu-used 3 -row-mt 1 -c:a libopus -b:a 160k $finisherWebm
if ($LASTEXITCODE -ne 0) { throw "Opening finisher WebM encode failed with exit code $LASTEXITCODE" }

Write-Output "Built $mp4"
Write-Output "Built $finisher"
Write-Output "Built $webm"
Write-Output "Built $finisherWebm"
