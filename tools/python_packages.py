"""The Python packages Setup.bat, AmigaSound_Setup.bat and AmigaMusic_Setup.bat install into the _python folder
(unicorn, numpy) are needed only while they run: each of them installs again what it needs. So each notes the
folder's entries before it starts (before) and at its end offers to remove what it added itself (offer): Enter
removes them; packages that were there before stay.
Usage: python -I tools/python_packages.py before <_python folder> <note file>
       python -I tools/python_packages.py offer <_python folder> <note file>"""
import os, sys, shutil

def entries(folder):
    return set(os.listdir(folder)) if os.path.isdir(folder) else set()

def before(folder, note):
    with open(note, 'w', encoding='utf-8') as f:
        f.write('\n'.join(sorted(entries(folder))) + ('\n' if os.path.isdir(folder) else ''))
        if not os.path.isdir(folder): f.write('<none>\n')

def offer(folder, note, answer=None):
    """-> True if something was removed."""
    if not os.path.exists(note):
        return False
    lines = open(note, encoding='utf-8').read().split('\n')
    os.remove(note)
    had = {x for x in lines if x and x != '<none>'}
    new = sorted(entries(folder) - had)
    if not new:
        return False
    names = sorted(x.split('-')[0] for x in new if x.endswith('.dist-info')) or new
    print()
    print(f'This run installed Python packages into the _python folder ({", ".join(names)}). The game does not need')
    print('them; Setup.bat, AmigaSound_Setup.bat and AmigaMusic_Setup.bat install them again when they need them.')
    if answer is None:
        try:
            answer = input('Remove them now? [Y/n] ')
        except EOFError:
            answer = ''
    if answer.strip().lstrip('\ufeff').lower() in ('n', 'no', 'e', 'ei'):
        print('They stay in the _python folder.')
        return False
    for x in new:
        path = os.path.join(folder, x)
        if os.path.isdir(path): shutil.rmtree(path, ignore_errors=True)
        else:
            try: os.remove(path)
            except OSError: pass
    left = [x for x in new if os.path.exists(os.path.join(folder, x))]
    if os.path.isdir(folder) and not os.listdir(folder):
        os.rmdir(folder)
    print('Could not remove: ' + ', '.join(left) if left else 'Removed.')
    return not left

if __name__ == '__main__':
    what, folder, note = sys.argv[1:4]
    before(folder, note) if what == 'before' else offer(folder, note)
