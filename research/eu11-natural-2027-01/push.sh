# push.sh LANG MESSAGE
cd /tmp/w/repo && git add -A asiavela/content && git commit -qm "AsiaVela $1: natural wording, $2 [skip ci]

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_014gqNrH8ytinxK9XXpzxvyG"; git push -q origin eu11:claude/project-thread-fsvr5k 2>&1 | tail -2; git log --oneline -1
mkdir -p /mnt/project-files/asiavela/eu11-natural-2027-01/edits/$1; cp /tmp/eu11/work/$1/edits/* /mnt/project-files/asiavela/eu11-natural-2027-01/edits/$1/; cp /tmp/eu11/*.py /tmp/eu11/*.md /tmp/eu11/*.sh /mnt/project-files/asiavela/eu11-natural-2027-01/
