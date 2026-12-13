#!/bin/bash
cd /home/claude/hvwork
date -u +%Y-%m-%dT%H:%M:%SZ > hv/pipeline/LOCK
git add hv/pipeline/LOCK hv/b42/aud/*.flac hv/b42/aud/asr_*.txt hv/b42/img/*.jpg hv/b42/ed/*.py hv/b42/ed/*.sh hv/b42/ed/words.json hv/b42/ed/plan.json hv/b42/proc.sh hv/b42/push.sh hv/pipeline/DURUM.md 2>/dev/null
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "B15: $1" && timeout 300 git push -q origin zd-gorseller 2>&1 | tail -2
git log -1 --format='%h %s'
