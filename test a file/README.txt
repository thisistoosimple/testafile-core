CLEANED PROJECT PACK - CORE + USEFUL FILES ONLY
Generated 2026-12-07 from "test a file.zip"

WHAT'S INSIDE
=============
Core (the prank chain - nothing works without these):
  Modules/Python/solfinale.py ........... main orchestrator (the script that gets launched)
  Modules/Python/Maitre.py .............. input freeze, window closer, typing, URLs
  Modules/Python/play_sound.py .......... sound engine + volume lock
  Modules/Python/open_img.py ............ fullscreen image engine
  Modules/Python/download_module.py ..... installs all pip dependencies on the target
  Modules/Python/Reader.py .............. remote-control listener (for distance.py mode)
  Modules/Python/*.mp3 .................. local sound caches (avoid YouTube re-downloads)
  Modules/VBS/pow_commande.vbs .......... hidden launcher for solfinale.py
  commandes modules python.txt .......... install / launch / STOP notes (your kill switch)

Useful (keep only if you use that feature):
  Modules/Python/distance.py ............ remote-control entry point
  Modules/Python/galtier.py ............. alternate orchestrator variant
  Modules/Python/cle_usb_retire.py ...... "USB disconnected" popup utility
  Modules/Python/commande_read.txt ...... command queue for Reader.py (stays empty)
  Modules/VBS/HideMaster.vbs ............ hide/unhide stick files
                                          (broken as-is: last line CacheTout "h", False -
                                          replace "h" with the real path before use)
  Modules/VBS/pow_commande_general.vbs .. hidden PowerShell command template
  Rubber Ducky/ ......................... ducky payloads (duckycode.txt + inject.bin),
                                          boogie.py, and traducteur.py (.py -> ducky)

CHANGES VS THE ORIGINAL ARCHIVE
===============================
Removed:
  - Ancien script/ (old monolith versions)
  - Modules/Python/moins_utiles/ (10 experiment scripts)
  - Modules/Python/commandes/ (old Reader prototypes)
  - Both __pycache__/ folders (regenerated automatically)
  - image.jpg (cache recreated by open_img.py)
  - supp.py, end_start_menu.bat, test.vbs, exec func.vbs, open_file.vbs (tests)
  - Duplicate copies of chainsaw.mp3 / cheese.mp3 / zombie.mp3 (sons/ versions)

Moved:
  - sons/pipe.mp3 -> Modules/Python/pipe.mp3 (play_sound.py checks for sounds in the
    current working directory, so sound caches must sit next to the .py files)

REMINDERS
=========
- Scripts expect the stick mounted as J: (working folder J:\cache\c);
  the ducky v2 payload expects U:\Music.
- To stop everything on a target PC, use the taskkill / Stop-Process commands
  documented in "commandes modules python.txt".
- Several scripts still contain offensive hardcoded text/URLs and personal
  paths (school server, usernames) - review before sharing this archive.
