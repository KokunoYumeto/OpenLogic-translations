#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
out=records/RESOURCES.tsv
if [ ! -f "$out" ]; then printf 'utc\tstep\tdisk_free_bytes\tMemAvailable_kib\tMemFree_kib\tMemTotal_kib\tmemory_max\n' > "$out"; fi
printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$(date -u +%FT%TZ)" "$1" "$(df -B1 . | awk 'END{print $4}')" "$(awk '/MemAvailable/{print $2}' /proc/meminfo)" "$(awk '/MemFree/{print $2}' /proc/meminfo)" "$(awk '/MemTotal/{print $2}' /proc/meminfo)" "$(cat /sys/fs/cgroup/memory.max 2>/dev/null || echo unavailable)" | tee -a "$out"
