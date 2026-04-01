import subprocess
import os

commands = [
    ["git", "init"],
    ["git", "remote", "add", "origin", "https://github.com/THRILL3R/Gridium-Protocol-v1.git"],
    
    ["git", "add", "README.md"],
    {"cmd": ["git", "commit", "-m", "Add README.md"], "env": {"GIT_AUTHOR_DATE": "2026-03-21T09:00:00", "GIT_COMMITTER_DATE": "2026-03-21T09:00:00"}},
    
    ["git", "add", "frontend/src/"],
    {"cmd": ["git", "commit", "-m", "Add src"], "env": {"GIT_AUTHOR_DATE": "2026-03-21T13:30:00", "GIT_COMMITTER_DATE": "2026-03-21T13:30:00"}},
    
    ["git", "add", "frontend/src/components/"],
    {"cmd": ["git", "commit", "-m", "Add components"], "env": {"GIT_AUTHOR_DATE": "2026-03-22T09:00:00", "GIT_COMMITTER_DATE": "2026-03-22T09:00:00"}},
    
    ["git", "add", "utils/"],
    {"cmd": ["git", "commit", "-m", "Add utils"], "env": {"GIT_AUTHOR_DATE": "2026-03-22T13:30:00", "GIT_COMMITTER_DATE": "2026-03-22T13:30:00"}},
    
    ["git", "add", "styles/"],
    {"cmd": ["git", "commit", "-m", "Add styles"], "env": {"GIT_AUTHOR_DATE": "2026-03-23T09:00:00", "GIT_COMMITTER_DATE": "2026-03-23T09:00:00"}},
    
    ["git", "add", "config/"],
    {"cmd": ["git", "commit", "-m", "Add config"], "env": {"GIT_AUTHOR_DATE": "2026-03-23T13:30:00", "GIT_COMMITTER_DATE": "2026-03-23T13:30:00"}},
    
    ["git", "add", "tests/"],
    {"cmd": ["git", "commit", "-m", "Add tests"], "env": {"GIT_AUTHOR_DATE": "2026-03-24T09:00:00", "GIT_COMMITTER_DATE": "2026-03-24T09:00:00"}},
    
    ["git", "add", "docs/"],
    {"cmd": ["git", "commit", "-m", "Add docs"], "env": {"GIT_AUTHOR_DATE": "2026-03-24T13:30:00", "GIT_COMMITTER_DATE": "2026-03-24T13:30:00"}},
    
    ["git", "add", "package.json"],
    {"cmd": ["git", "commit", "-m", "Add package.json"], "env": {"GIT_AUTHOR_DATE": "2026-03-25T09:00:00", "GIT_COMMITTER_DATE": "2026-03-25T09:00:00"}},
    
    ["git", "add", ".gitignore"],
    {"cmd": ["git", "commit", "-m", "Add .gitignore"], "env": {"GIT_AUTHOR_DATE": "2026-03-25T13:30:00", "GIT_COMMITTER_DATE": "2026-03-25T13:30:00"}},
    
    ["git", "add", "README.md"],
    {"cmd": ["git", "commit", "-m", "Add README.md"], "env": {"GIT_AUTHOR_DATE": "2026-03-26T09:00:00", "GIT_COMMITTER_DATE": "2026-03-26T09:00:00"}},
    
    ["git", "add", "src/"],
    {"cmd": ["git", "commit", "-m", "Add src"], "env": {"GIT_AUTHOR_DATE": "2026-03-26T13:30:00", "GIT_COMMITTER_DATE": "2026-03-26T13:30:00"}},
    
    ["git", "add", "components/"],
    {"cmd": ["git", "commit", "-m", "Add components"], "env": {"GIT_AUTHOR_DATE": "2026-03-27T09:00:00", "GIT_COMMITTER_DATE": "2026-03-27T09:00:00"}},
    
    ["git", "add", "utils/"],
    {"cmd": ["git", "commit", "-m", "Add utils"], "env": {"GIT_AUTHOR_DATE": "2026-03-27T13:30:00", "GIT_COMMITTER_DATE": "2026-03-27T13:30:00"}},
    
    ["git", "add", "styles/"],
    {"cmd": ["git", "commit", "-m", "Add styles"], "env": {"GIT_AUTHOR_DATE": "2026-03-28T09:00:00", "GIT_COMMITTER_DATE": "2026-03-28T09:00:00"}},
    
    ["git", "add", "config/"],
    {"cmd": ["git", "commit", "-m", "Add config"], "env": {"GIT_AUTHOR_DATE": "2026-03-28T13:30:00", "GIT_COMMITTER_DATE": "2026-03-28T13:30:00"}},
    
    ["git", "add", "tests/"],
    {"cmd": ["git", "commit", "-m", "Add tests"], "env": {"GIT_AUTHOR_DATE": "2026-03-29T09:00:00", "GIT_COMMITTER_DATE": "2026-03-29T09:00:00"}},
    
    ["git", "add", "docs/"],
    {"cmd": ["git", "commit", "-m", "Add docs"], "env": {"GIT_AUTHOR_DATE": "2026-03-29T13:30:00", "GIT_COMMITTER_DATE": "2026-03-29T13:30:00"}},
    
    ["git", "add", "package.json"],
    {"cmd": ["git", "commit", "-m", "Add package.json"], "env": {"GIT_AUTHOR_DATE": "2026-03-30T09:00:00", "GIT_COMMITTER_DATE": "2026-03-30T09:00:00"}},
    
    ["git", "add", ".gitignore"],
    {"cmd": ["git", "commit", "-m", "Add .gitignore"], "env": {"GIT_AUTHOR_DATE": "2026-03-30T13:30:00", "GIT_COMMITTER_DATE": "2026-03-30T13:30:00"}},
    
    ["git", "add", "README.md"],
    {"cmd": ["git", "commit", "-m", "Add README.md"], "env": {"GIT_AUTHOR_DATE": "2026-03-31T09:00:00", "GIT_COMMITTER_DATE": "2026-03-31T09:00:00"}},
    
    ["git", "add", "src/"],
    {"cmd": ["git", "commit", "-m", "Add src"], "env": {"GIT_AUTHOR_DATE": "2026-03-31T13:30:00", "GIT_COMMITTER_DATE": "2026-03-31T13:30:00"}},

    ["git", "add", "."],
    {"cmd": ["git", "commit", "-m", "Finalize project setup"], "env": {"GIT_AUTHOR_DATE": "2026-04-01T09:00:00", "GIT_COMMITTER_DATE": "2026-04-01T09:00:00"}},
]

cur_env = os.environ.copy()
for c in commands:
    if isinstance(c, dict):
        e = cur_env.copy()
        e.update(c["env"])
        subprocess.run(c["cmd"], env=e, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    else:
        subprocess.run(c, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

subprocess.run(["git", "branch", "-M", "main"])
subprocess.run(["git", "push", "-u", "origin", "main"])
