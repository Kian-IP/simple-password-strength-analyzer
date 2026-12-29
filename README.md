# Password Strength Analyzer

A small command-line tool that rates a password and explains how to improve it.

## Features
- Length and character variety estimate
- Detects common passwords, including simple substitutions (`P@ssw0rd`)
- Detects personal information inside the password
- Flags repeated characters and keyboard patterns
- Hidden input; nothing is stored or sent

## Run
Requires Python 3.8+, no extra packages.

    python analyzer.py

## Limitations
This is a learning project. The estimate assumes random characters, so it can
overrate passwords made of predictable words. The common password list is very
short. Use test passwords, not your real ones.
