# ISRO Antariksh Week 1 Study Guide

Use this as a first pass through the topics. Follow your instructor's rules and local safety procedures whenever they are stricter.

## Digital safety

- Treat unexpected links and attachments cautiously. Check the sender through a separate trusted channel and go to important services by typing their known address yourself.
- Use a unique password for each account, preferably stored in a reputable password manager, and turn on multi-factor authentication.
- Never share passwords, one-time codes, recovery codes, or private documents in messages or screenshots.
- Keep Windows, browsers, and security software updated. Back up important work to an approved location.
- Do not plug in an unknown USB device or run commands and downloads from a source you do not trust.

## Basic lab safety

- Read the lab rules and ask the instructor before using equipment you have not used before.
- Keep food and drinks away from equipment. Keep hands and the work area dry, cables tidy, and walkways clear.
- Check equipment and cables for visible damage. Do not use damaged equipment; tell the instructor.
- Do not open power supplies, batteries, or other equipment, bypass guards, or work on powered hardware unless the instructor has explicitly trained and authorized you.
- Follow the lab's electrostatic-discharge (ESD) procedure when handling components. Learn where the exits and first-aid supplies are before work begins.

## Hardware basics

- The CPU executes program instructions.
- RAM holds information programs are actively using; it is temporary and clears when power is off.
- Storage, such as an SSD, keeps files when the computer is off.
- Input devices send information to a computer; output devices present information from it.
- The motherboard connects components. Network hardware connects a device to a network.

Do not open a computer or handle internal components for this lesson. Identify components from labels, diagrams, or instructor-approved equipment instead.

## Operating system basics

An operating system (OS) manages hardware, files, accounts, and applications. Windows is the OS on this computer. Programs run under accounts and permissions; use your own account and do not bypass restrictions set by an instructor or administrator.

## Files and folders

A file has a name and often an extension, such as `.txt`, `.py`, or `.ipynb`. A folder groups files. A path describes where an item is located. A full path starts at a drive, while a relative path starts from the current folder. Check a path before opening or moving files, and keep backups of important work.

## Safe PowerShell navigation

These commands inspect or navigate files; they do not delete anything.

| Command | What it does |
| --- | --- |
| `Get-Location` | Shows the current folder. |
| `Get-ChildItem` | Lists files and folders in the current folder. |
| `Set-Location .\isro-antariksh-week1` | Moves the terminal into the ISRO project folder. |
| `Test-Path .\README.md` | Checks whether that path exists. |
| `Get-Content .\README.md` | Displays a text file's contents. |
| `New-Item -ItemType Directory -Name notes` | Creates a folder named `notes` in the current folder. |

Run navigation commands only in folders you recognize. Do not paste commands from unknown messages or websites, and ask before using commands that change or remove files.

## Self-check

Answer in your own words; no answers are supplied here.

1. What would you do with a damaged cable or an unfamiliar lab tool?
2. Which component holds active program data temporarily, and which keeps files when power is off?
3. What is the difference between a file name and a path?
4. Which command shows your current folder? Which command lists its contents?
5. Name two things you should never include in a screenshot shared for a report.

## Reference responses

1. Stop using damaged equipment and report it to the instructor. Do not use unfamiliar equipment until the instructor has explained the safe procedure.
2. RAM holds active program data temporarily. An SSD or hard drive keeps files when the computer is off.
3. A file name identifies an item; its path describes where it is stored.
4. `Get-Location` shows the current folder. `Get-ChildItem` lists its contents.
5. Do not show passwords or one-time codes, and keep private account details or personal files out of the image.