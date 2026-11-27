$ErrorActionPreference='Stop'
New-Item -ItemType Directory -Force -Path 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\_runner' | Out-Null
New-Item -ItemType Directory -Force -Path 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\_mcp\state' | Out-Null
New-Item -ItemType Directory -Force -Path 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\_rules' | Out-Null
New-Item -ItemType Directory -Force -Path 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\ref\layouts' | Out-Null
New-Item -ItemType Directory -Force -Path 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\logs' | Out-Null
New-Item -ItemType Directory -Force -Path 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\work' | Out-Null
New-Item -ItemType Directory -Force -Path 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\qa' | Out-Null
New-Item -ItemType Directory -Force -Path 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\out\compare' | Out-Null
Write-Output 'MKDIR_OK'
