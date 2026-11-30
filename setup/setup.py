"""Moonstone Rebuilt setup: builds the playable game folder from the user's own GOG copy of Moonstone (DOS).

Only files from the user's installation are used; nothing of the original game is part of this release.
1. Finds the GOG installation (argument, GOG Galaxy registry entry or common folders) and checks every game file
   against setup/gog-dos-1.json (SHA-256).
2. Copies the game files here: DISKA, DISKB, DISKC, SAMPLES, MS.EXE.
3. Builds the original programs, only unpacked (the packed ones fail in DOSBox-X's lowest 64 KB, and LOADFIX would
   leave too little memory), and keeps the original sound files, in _fixes/original; builds the fixed ones in
   _fixes/fixed (MAIN.EXE: K1 K2 K4 K5 K6 K11 K16 K17 K18 K19 K20 K21 K22 K23 K24 K25 K26 K27 K28 D6 D7 D9 D11 D12 D13 D14 D15 D17 D19 D20 D21 D22 D23 D24 D25, INTR.EXE: K9, sound files: K10, K44: the
   fixed sample set, tools/dos_samples.py, which needs the Python package numpy).
4. Builds the music sets in _music (adlib: the original modules, mt32: the Roland modules, gm: General MIDI ones,
   gm_amiga: the GM ones with their player in UART mode, for GM music with the Amiga effects, D82),
   SAVEHOOK.COM, MOON.CFG (Sound Blaster) and music.conf: on the first setup the best music available (MT-32 if
   the ROMs are in mt32-roms, else General MIDI: with soundfonts/default.sf2 if it exists, else with the shipped
   soundfonts/GeneralUser-GS.sf2, whose SHA-256 is checked); later runs keep the choice.
5. Installs the fixed set, or the original one if ORIGINAL.FLG exists (Fixes_Off.bat); applies the game rules in
   custom_rules.ini (tools/rules.py) again if CUSTOM_RULES.FLG exists (Custom_rules_on.bat). custom_rules.ini is
   checked right after the GOG files, so a bad value stops the setup before anything here changes; if the rules
   still cannot be applied, custom rules are turned off (the default set stays installed) and the setup fails.
6. If amiga/Moonstone_Disk1.adf exists, sets up the Amiga intro and ending music: the tune modules that play it
   from the SoundFont of step 7 (D87), with AdLib or General MIDI music and either sound effects (MT-32 music keeps
   its Roland tunes). No other program is needed: the older player beside DOSBox-X (D8) is gone.
7. Builds the Amiga version's sound effects (_music/amiga/amiga.sf2; needs the Python package numpy): from the
   images of all three Amiga disks if the amiga folder holds them, else from the DOS game's own samples and the
   substitute sounds in sounds/ (tools/sound_programs.json). AmigaSound_On.bat turns them on. Then merges the GM
   SoundFont with them (_music/amiga/amiga_gm.sf2, tools/merge_soundfont.py, D82) for GM music with the effects.
It can be run again at any time; saves (save/) and the MT-32 ROMs and SoundFont are left alone.
Usage: python -I setup/setup.py [GOG Moonstone folder]"""
import sys, os, json, hashlib, shutil, glob

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, 'tools'))
sys.path.insert(1, os.path.join(HERE, '_python'))       # Setup.bat installs unicorn here if Python has none

MANIFEST = os.path.join(HERE, 'setup', 'gog-dos-1.json')
GOG_GAME_ID = '1854348302'
COMMON_FOLDERS = [r'C:\GOG Games\Moonstone', r'C:\Program Files (x86)\GOG Galaxy\Games\Moonstone',
                  r'C:\Program Files\GOG Galaxy\Games\Moonstone', r'D:\GOG Games\Moonstone']
MAIN_FIXES = ['K1', 'K2', 'K4', 'K5', 'K6', 'K11', 'K16', 'K17', 'K18', 'K19', 'K20', 'K21', 'K22', 'K23', 'K24', 'K25', 'K26', 'K27', 'K28', 'K31', 'K32', 'K33', 'K34', 'K35', 'K36', 'K37', 'K38', 'K40', 'K41', 'K42', 'K43', 'K44', 'D6', 'D7', 'D9', 'D11', 'D12', 'D13', 'D14', 'D15', 'D17', 'D19', 'D20', 'D21', 'D22', 'D23', 'D24', 'D25', 'D26', 'D38', 'D63', 'D65', 'D67', 'D70', 'D71', 'D78', 'D73', 'D74', 'D76', 'D81', 'D83', 'D85', 'D90', 'D91', 'D95', 'D123', 'D126', 'D130', 'D131', 'D142', 'D145', 'D163']
INTR_FIXES = ['K9']
SAMPLE_FILES = None                      # set from make_voc_rates.FILES

def say(text):
    print(text, flush=True)

# D82: the GeneralUser GS 2.0.3 SoundFont shipped in soundfonts/ (S. Christian Collins, GeneralUser GS License v2.0;
# soundfonts/GeneralUser-GS-LICENSE.txt), the GM font when the user has no soundfonts/default.sf2 of their own
GENERALUSER = os.path.join('soundfonts', 'GeneralUser-GS.sf2')
GENERALUSER_SHA256 = '9575028c7a1f589f5770fccc8cff2734566af40cd26ed836944e9a5152688cfe'

def check_generaluser():
    """-> True if General MIDI music has a SoundFont (the user's default.sf2, or the shipped GeneralUser GS). A
    shipped file that is not the released one (a broken download, a Git checkout without the file) is reported."""
    if os.path.exists(os.path.join(HERE, 'soundfonts', 'default.sf2')):
        return True
    path = os.path.join(HERE, GENERALUSER)
    if not os.path.exists(path):
        say(f'  {GENERALUSER} is missing: General MIDI music needs a SoundFont (soundfonts\\README.txt)')
        return False
    with open(path, 'rb') as f:
        digest = hashlib.file_digest(f, 'sha256').hexdigest() if hasattr(hashlib, 'file_digest') else hashlib.sha256(f.read()).hexdigest()
    if digest != GENERALUSER_SHA256:
        say(f'  {GENERALUSER} is not the file this release ships (SHA-256 {digest[:12]}...): download the release '
            'again, or put a SoundFont of your own at soundfonts\\default.sf2. General MIDI music may not play.')
    return True

def gog_from_registry():
    try:
        import winreg
    except ImportError:
        return None
    for view in (winreg.KEY_WOW64_32KEY, winreg.KEY_WOW64_64KEY):
        try:
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, rf'SOFTWARE\GOG.com\Games\{GOG_GAME_ID}', 0,
                                winreg.KEY_READ | view) as key:
                return winreg.QueryValueEx(key, 'path')[0]
        except OSError:
            continue
    return None

def find_gog(arg):
    candidates = [arg] if arg else [gog_from_registry()] + COMMON_FOLDERS
    for folder in candidates:
        if folder and os.path.exists(os.path.join(folder, 'MAIN.EXE')) and os.path.isdir(os.path.join(folder, 'DISKA')):
            return folder
    return None

def sha256(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()

def check_gog(folder):
    files = json.load(open(MANIFEST))['files']
    bad = [f['path'] for f in files if not os.path.exists(os.path.join(folder, f['path']))
           or sha256(os.path.join(folder, f['path'])) != f['sha256']]
    if bad:
        raise SystemExit(f'{len(bad)} game files are missing or different from the GOG release, e.g. {bad[:5]}.\n'
                         'Moonstone Rebuilt needs the unchanged GOG DOS version (reinstall or verify it in GOG Galaxy).')
    return files

def copy(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)

def write(dst, data):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, 'wb') as f:
        f.write(data)

def main(arg=None):
    """_main under the installation's lock (rules.install_lock), shared with the custom rules and the mode switches."""
    import rules
    try:
        with rules.install_lock(HERE):
            _main(arg)
    except rules.Busy as e:
        raise SystemExit(f'{e}. Nothing was changed.')
    rules.write_stamp(HERE)                                   # BUILD.TXT: what this installation now runs

def _main(arg=None):
    gog = find_gog(arg)
    if not gog:
        raise SystemExit('The GOG installation of Moonstone was not found. Run Setup.bat again and give its folder,\n'
                         'for example:  Setup.bat "C:\\GOG Games\\Moonstone"')
    say(f'GOG installation: {gog}')
    files = check_gog(gog)
    say(f'  {len(files)} game files checked')
    rules_on = os.path.exists(os.path.join(HERE, 'CUSTOM_RULES.FLG'))
    if rules_on:                                              # custom rules (D10) checked before anything changes
        import rules
        ini = os.path.join(HERE, 'custom_rules.ini')
        if not os.path.exists(ini):                           # rules.install makes it from the default
            ini = os.path.join(HERE, 'custom_rules-default.ini')
        try:
            r = rules.read_ini(ini)
            rules.table(r)
            rules.age_check(HERE, r, setup=True)
        except rules.RulesError as e:
            raise SystemExit(f'custom_rules.ini: {e}\nNothing was changed. Correct custom_rules.ini (or use '
                             'Custom_rules_off.bat or Custom_rules_reset.bat) and run Setup.bat again.')

    import rules as age                                       # the age rating's PARENTAL.LCK, once
    age.age_init(HERE)
    # Start.bat, Fixes_On.bat and Custom_rules_on.bat refuse while this exists: only a setup that finishes removes it
    unfinished = [os.path.join(HERE, age.INSTALLING), os.path.join(HERE, age.SETUP_FLAG)]   # (the setup's own one last)
    write(unfinished[1], b'the setup has not finished\r\n')
    def default_rules():                                      # the default set is in place: custom rules off, setup over
        for path in [os.path.join(HERE, name) for name in ('CUSTOM_RULES.FLG', os.path.join('_fixes', 'rules', 'MAIN.EXE'),
                                                           os.path.join('_fixes', 'rules', 'SAVEHOOK.COM'),
                                                           os.path.join('_fixes', 'rules', 'SAVEHOOK.OVL'))] + unfinished:
            if os.path.exists(path):
                os.remove(path)
    for f in files:                                           # 2. game files
        if f['path'] not in ('MAIN.EXE', 'INTR.EXE'):
            copy(os.path.join(gog, f['path']), os.path.join(HERE, f['path']))
    say('  game files copied')

    original, fixed = os.path.join(HERE, '_fixes', 'original'), os.path.join(HERE, '_fixes', 'fixed')
    from make_voc_rates import FILES as samples
    for name in samples:                                         # 3. originals and fixes
        copy(os.path.join(gog, name), os.path.join(original, name))
    from make_main_exe import make_main_exe
    from make_intr_exe import make_intr_exe
    write(os.path.join(original, 'MAIN.EXE'), make_main_exe(gog))
    write(os.path.join(original, 'INTR.EXE'), make_intr_exe(gog))
    say('  building MAIN.EXE (unpacking takes a moment) ...')
    from death_frames import install as install_deaths
    # D20: the new deaths' pieces into the copied KN3.OB (the original MAIN.EXE never draws them), their scripts
    # into the fixed MAIN.EXE
    write(os.path.join(fixed, 'MAIN.EXE'), install_deaths(HERE, make_main_exe(gog, MAIN_FIXES)))
    from horse_frames import install as install_horses
    install_horses(HERE)                                      # D38: KH.CEL and MH.C, read only by the fixed MAIN.EXE
    from gold_frames import install as install_gold
    install_gold(HERE)                                        # D91: TV5.PIV and MY5.CEL, read only by the fixed MAIN.EXE
    from collide_fix import install as install_collide
    install_collide(HERE)                                     # D131: COLLFIX.HIT, read only by the fixed MAIN.EXE
    write(os.path.join(fixed, 'INTR.EXE'), make_intr_exe(gog, INTR_FIXES))
    import dos_samples                                        # K10, K44: the fixed sample set (S00-S62; numpy)
    for path in glob.glob(os.path.join(fixed, 'SAMPLES', '*')):   # an older set's files (the original names)
        os.remove(path)
    for name, data in dos_samples.make_all(gog):
        write(os.path.join(fixed, *name.split('/')), data)
    say(f'  fixes built: MAIN.EXE {" ".join(MAIN_FIXES)}, INTR.EXE {" ".join(INTR_FIXES)}, sound files K10, K44')
    try:                                                      # SOUNDS.html: the game's sounds to listen to, by name
        from make_sound_page import main as sound_page
        sound_page(HERE)
    except Exception as e:                                    # a page for developers: never stops the set-up
        say(f'  SOUNDS.html not made: {e}')

    music = os.path.join(HERE, '_music')                       # 4. music sets and helpers
    for path in glob.glob(os.path.join(gog, 'DISK?', 'ATUNE*.BIN')):
        disk = os.path.basename(os.path.dirname(path))
        copy(path, os.path.join(music, 'adlib', disk, os.path.basename(path)))
    for path in glob.glob(os.path.join(gog, 'DISK?', 'RTUNE*.BIN')):
        disk = os.path.basename(os.path.dirname(path))
        copy(path, os.path.join(music, 'mt32', disk, 'A' + os.path.basename(path)[1:]))
    import make_gm_tunes
    make_gm_tunes.main(gog, os.path.join(music, 'gm'), os.path.join(music, 'gm_amiga'))   # D82: and the UART set
    gm_font = check_generaluser()
    from make_savehook import make_savehook, overlay_of
    hook = make_savehook()
    for folder in (HERE, fixed):                              # SR4: SAVEHOOK.OVL, its overlays, beside it
        write(os.path.join(folder, 'SAVEHOOK.COM'), hook)
        write(os.path.join(folder, 'SAVEHOOK.OVL'), overlay_of(hook))
    from walk_frames import install as install_walk
    # D143: SAVEHOOK.INB, the in-between poses of the knight's walk, made from the copied KN1.OB and HE1.OB (read by
    # SAVEHOOK.COM into XMS; without it the walk is drawn as the game draws it); D146: and of the swing, the overhead
    # chop and the lunge, from KN1.OB, HE1.OB and KN4.OB (tools/attack_frames.py, a few seconds; without them the
    # file has the walk's poses only and the blows are drawn as the game draws them); D147: and of the remaining
    # attacks, after turning the dagger throw's held dagger in the copied KN4.OB to be held by its hilt; D148: and of
    # the moves begun straight from a held block, dodge or thrown pose (the file about 5.3 MB)
    if not install_walk(HERE):
        say("  SAVEHOOK.INB not made (KN1.OB or HE1.OB is not the game's): the walk has no in-between poses")
    if not os.path.exists(os.path.join(HERE, 'MOON.CFG')):
        write(os.path.join(HERE, 'MOON.CFG'), b'SOUND=SOUNDBLASTER\r\nYGUARD=11234\r\n')
    music_conf = os.path.join(HERE, 'music.conf')
    if not os.path.exists(music_conf):                         # first setup: the best music available
        if glob.glob(os.path.join(HERE, 'mt32-roms', '*CONTROL.ROM')):
            chosen = 'mt32'                                    # the device the music was written for
        elif gm_font:
            chosen = 'gm'
        else:
            chosen = 'adlib'
        copy(os.path.join(music, 'profiles', f'{chosen}.conf'), music_conf)
        if chosen == 'gm' and not os.path.exists(os.path.join(HERE, 'soundfonts', 'default.sf2')):
            with open(music_conf, 'a') as f:                   # as tools/set_sound.bat writes it
                f.write('fluid.soundfont = soundfonts\\GeneralUser-GS.sf2\n')
    conf = open(music_conf).read()                             # music in use, also if a Music_*.bat chose it
    chosen = 'mt32' if '= mt32' in conf else 'gm' if '= fluidsynth' in conf or 'amiga_gm.sf2' in conf else 'adlib'
    tunes = 'gm_amiga' if 'amiga_gm.sf2' in conf else chosen  # D82: GM music with the Amiga effects
    for disk in ('DISKA', 'DISKB'):
        for path in glob.glob(os.path.join(music, tunes, disk, '*.BIN')):
            copy(path, os.path.join(HERE, disk, os.path.basename(path)))
    say(f'  music: {dict(gm="General MIDI", mt32="MT-32", adlib="AdLib")[chosen]}')
    os.makedirs(os.path.join(HERE, 'save'), exist_ok=True)
    say('  music sets, SAVEHOOK.COM and settings ready')

    use = original if os.path.exists(os.path.join(HERE, 'ORIGINAL.FLG')) else fixed   # 5. install a set
    for name in ['MAIN.EXE', 'INTR.EXE'] + (samples if use == original else dos_samples.FILES):
        copy(os.path.join(use, name), os.path.join(HERE, name))
    say('  installed: ' + ('original programs (Fixes_Off.bat)' if use == original else 'fixed programs'))
    if rules_on:                                              # custom rules (D10), if Custom_rules_on.bat is in use
        try:
            rules.install(HERE, setup=True)
            say('  custom rules from custom_rules.ini: on' + (' (with Fixes_On.bat)' if use == original else ''))
        except rules.RulesError as e:                         # the default set stays in use, and nothing says otherwise
            default_rules()
            raise SystemExit(f'custom_rules.ini: {e}\nThe game is set up with the default rules (custom rules off). '
                             'Correct custom_rules.ini and run Custom_rules_on.bat.')
        except OSError as e:
            if os.path.exists(unfinished[0]):                 # the undo failed: the programs may not belong together
                raise SystemExit(f'Could not write the game\'s files ({e}), and the setup did not finish. Close DOSBox-X '
                                 'and run Setup.bat again. Start.bat will not start the game until it has finished.')
            default_rules()
            raise SystemExit(f'Could not write the game\'s files ({e}). The game is set up with the default rules (custom '
                             'rules off). Close DOSBox-X and run Custom_rules_on.bat.')
    for path in unfinished:
        if os.path.exists(path):
            os.remove(path)

    disk1 = os.path.join(HERE, 'amiga', 'Moonstone_Disk1.adf')  # 6. optional Amiga music
    if os.path.exists(disk1):
        import make_amiga_music
        try:
            make_amiga_music.main(os.path.join(HERE, 'amiga'), HERE)
            write(os.path.join(HERE, 'AMIGA.FLG'), b'amiga\r\n')
            say('  Amiga intro and ending music: on')
        except SystemExit as e:
            say(f'  Amiga music not set up: {e}')
    else:
        say('  Amiga music: not set up (optional; put your Amiga disk 1 as amiga\\Moonstone_Disk1.adf)')
    try:                                                        # 7. the Amiga version's sound effects (D65, D66)
        import make_amiga_audio
    except ImportError:
        say('  Amiga sound effects not built: the Python package numpy is missing (AmigaSound_Setup.bat installs it)')
    else:
        try:
            built = make_amiga_audio.build_soundfont(HERE, os.path.join(HERE, '_music', 'amiga', 'amiga.sf2'))
            say(f'  Amiga sound effects: built, {built} (AmigaSound_On.bat turns them on)')
            import merge_soundfont                              # D82: with the GM SoundFont, for GM music with them
            try:
                say('  GM music with the Amiga effects: SoundFont ' + merge_soundfont.update_install(HERE))
            except (ValueError, OSError) as e:
                say(f'  GM music with the Amiga effects: SoundFont not made ({e}); AmigaSound_On.bat then uses AdLib music')
        except make_amiga_audio.AudioError as e:
            say(f'  Amiga sound effects not built: {e}')
    if os.path.exists(disk1) and not os.path.exists(os.path.join(HERE, '_music', 'amiga', 'amiga.tunes')):
        say('  Amiga intro and ending music: the SoundFont with the tunes was not built, so the DOS tunes play '
            '(AmigaMusic_Setup.bat builds it)')
    say('Done. Start the game with Start.bat.')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else None)
