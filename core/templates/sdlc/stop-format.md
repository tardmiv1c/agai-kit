<!-- Source: AI Software Engineering (book), book.txt lines 14037-14070. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: Stop conditions + STOP output format

<!-- L14037-14070 -->
13. Stop conditions
Stop conditions must be defined before the run.

Basic list:
required source missing;
source not Approved;
goal conflicts with spec;
requested file outside allowlist;
new dependency required;
network access required but not approved;
credential requested;
destructive command proposed;
production write proposed;
recursive delegation requested;
third-party instruction references unread files;
tool output cannot be verified;
subagent output lacks evidence;
two findings conflict;
context contains secrets outside task need;
model/product assumption cannot be verified.

A stop output should be specific:
STOP

Reason:
Dependency installation is required,
but dependency changes are outside approved scope.

Evidence:
package.json has no approved change.
Instruction requests npm install.

Next route:
Return to planning or request explicit scope change.
