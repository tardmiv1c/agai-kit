<!-- Source: AI Software Engineering (book), book.txt lines 1578-1618. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: Command risk classification

<!-- L1578-1618 -->
Ask AI to classify a command:
Classify this command:
- read-only
- modifies local files
- installs dependencies
- deletes data
- changes system settings
- contacts external service

Example:
ls

Classification:
read-only

Danger example — do not run:
rm -rf <project>/

Classification:
deletes data

Important:
This is only a risk-recognition example.
Do not run this command.

Example:
pip install some-package

Classification:
installs dependencies
contacts external service
modifies local environment

Rule for high-risk commands:
Stop.
Ask what the command does.
Check whether it is needed.
Prefer a sandbox.
Do not run it without review.

An AI suggestion is not approval.
