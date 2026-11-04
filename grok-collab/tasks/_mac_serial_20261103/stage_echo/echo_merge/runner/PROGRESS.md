# PROGRESS（echo_merge）
- 工程目录：/Users/zhaohaoyang/Documents/Codex/echo_merge
- runner 目录：/Users/zhaohaoyang/Documents/Codex/echo_merge/runner（run_s1.sh → run_seg.sh）；由串行 runner /Users/zhaohaoyang/Documents/Codex/_serial_20261103/run_serial.sh 调起
- PID：见 RUNNING.lock 的 pid=，codex 进程见 runner/logs/codex_echo_S1a.pid
- 日志：runner/logs/echo_S1a.runner.log、runner/logs/codex_echo_S1a.err.log
- 单独重启 S1a（先确认无活锁）：cd ~/Documents/Codex/echo_merge && nohup caffeinate -i /bin/bash runner/run_s1.sh S1a gpt-6-astra max > runner/logs/s1a.nohup.out 2>&1 &
