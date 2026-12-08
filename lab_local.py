"""Kiểm thử Git phân tán bằng hai bare repo cục bộ, không cần tài khoản cloud."""
from pathlib import Path
import subprocess, tempfile, shutil, sys

ROOT = Path(__file__).resolve().parent

def run(cwd, *args, expected=0):
    p = subprocess.run(args, cwd=cwd, text=True, capture_output=True)
    if p.returncode != expected:
        raise RuntimeError(f'{args}: {p.returncode}\n{p.stdout}\n{p.stderr}')
    return p.stdout.strip()

def git(cwd, *args, expected=0):
    return run(cwd, 'git', *args, expected=expected)

def identity(repo, name):
    git(repo, 'config', 'user.name', name)
    git(repo, 'config', 'user.email', name.lower()+'@example.invalid')

with tempfile.TemporaryDirectory(prefix='git-lab-') as directory:
    base = Path(directory)
    hub, lab, a, b = [base/x for x in ('hub.git','lab.git','alice','bob')]
    for remote in (hub, lab):
        git(base, 'init', '--bare', '--initial-branch=main', str(remote))
    a.mkdir(); git(a, 'init', '-b', 'main'); identity(a, 'Alice')
    for file in ('calculator.py','.gitignore','.gitlab-ci.yml'):
        shutil.copy2(ROOT/file, a/file)
    shutil.copytree(ROOT/'tests', a/'tests', ignore=shutil.ignore_patterns('__pycache__'))
    shutil.copytree(ROOT/'.github', a/'.github')
    (a/'message.txt').write_text('original\n')
    git(a, 'add', '.'); git(a, 'commit', '-m', 'Initial project')
    git(a, 'remote', 'add', 'origin', str(hub)); git(a, 'remote', 'add', 'mirror', str(lab))
    git(a, 'push', '-u', 'origin', 'main'); git(a, 'push', 'mirror', 'main')
    git(base, 'clone', str(hub), str(b)); identity(b, 'Bob')
    assert git(a,'rev-parse','HEAD') == git(b,'rev-parse','HEAD')
    print('TC01 PASS: clone contains same commit')
    git(a, 'switch', '-c', 'feature/alice'); (a/'message.txt').write_text('alice\n')
    git(a,'add','message.txt'); git(a,'commit','-m','Alice edits message')
    git(a,'switch','main'); git(a,'merge','--no-ff','feature/alice','-m','Merge Alice')
    git(a,'push','origin','main')
    git(b,'switch','-c','feature/bob'); (b/'message.txt').write_text('bob\n')
    git(b,'add','message.txt'); git(b,'commit','-m','Bob edits message')
    git(b,'fetch','origin'); git(b,'merge','origin/main',expected=1)
    assert 'UU message.txt' in git(b,'status','--short')
    print('TC02 PASS: competing edits cause merge conflict')
    (b/'message.txt').write_text('alice and bob\n'); git(b,'add','message.txt'); git(b,'commit','-m','Resolve conflict')
    git(b,'push','origin','feature/bob'); git(a,'fetch','origin'); git(a,'merge','--no-ff','origin/feature/bob','-m','Merge Bob')
    git(a,'push','origin','main'); print('TC03 PASS: conflict resolved and merged')
    git(a,'push','mirror','main')
    one = git(hub,'rev-parse','main'); two = git(lab,'rev-parse','main'); assert one == two
    print('TC04 PASS: both remotes share main commit', one[:12])
    # Mô phỏng remote origin mất kết nối; commit vẫn chạy tại local.
    git(a,'remote','set-url','origin',str(base/'missing.git'))
    (a/'offline.txt').write_text('offline commit\n'); git(a,'add','offline.txt'); git(a,'commit','-m','Work offline')
    result=subprocess.run(['git','fetch','origin'],cwd=a,capture_output=True)
    assert result.returncode != 0
    git(a,'log','-1','--oneline'); print('TC05 PASS: local commit works while remote unavailable')
    git(a,'remote','set-url','origin',str(hub)); git(a,'push','origin','main'); git(a,'push','mirror','main')
    assert git(hub,'rev-parse','main') == git(lab,'rev-parse','main')
    git(a,'revert','--no-edit','HEAD'); assert not (a/'offline.txt').exists()
    git(a,'push','origin','main'); git(a,'push','mirror','main')
    print('TC06 PASS: revert makes a new commit and removes offline.txt')
    print('6/6 local Git scenarios passed.')
