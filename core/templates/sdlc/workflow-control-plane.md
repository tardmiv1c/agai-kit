<!-- Source: AI Software Engineering (book), book.txt lines 14474-14496,16448-16494. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: Run state + step contract + control-plane packet

<!-- L14474-14496 -->
17.2. The workflow control plane and run_id
The workflow control plane records run progress. It is not model memory. Each run needs a run_id, status, current
step, owner, input/output references, and approval state. Durable state shows which step finished and what may happen
after a restart or failure.
run_id -> state -> allowed next step -> evidence reference -> decision

The control plane does not replace the agent runtime. The agent runtime does not replace CI/CD. Neither creates
human authority.

17.3. Structured contracts between steps
Each transition passes a small structured contract, not a free-form summary.
run_id:
contract_version:
input references:
trust classification:
requested action:
allowed tools:
expected output schema:

evidence references:
stop conditions:

<!-- L16448-16494 -->
Required packet
Create these documents or tables:
WORKFLOW_CONTROL_PLANE.md
RUN_STATE_TABLE.md
STEP_CONTRACTS.md
RETRY_TIMEOUT_IDEMPOTENCY.md
TRUST_AND_PERMISSION_BOUNDARIES.md
APPROVAL_AND_EVIDENCE_MAP.md
FAILURE_AND_STOP_REGISTER.md

They must show:

  •     a unique run_id, state owner and allowed next state;
  •     trigger, control plane, agent runtime, worker, CI/CD and human boundaries;
  •     input/output schema version, trust classification and evidence reference for each step;
  •     which routing is deterministic and which decision is agentic;
  •     timeout, retry rule, idempotency assumption and compensation or human-stop decision for every external
        effect;
  •     least-privilege files, commands, network and credential boundary;
  •     MCP client/server placement, if MCP is used;
  •     failure, prompt-injection and stop paths;
  •     a decision whether a single agent, deterministic workflow or no agent is safer for the scenario.

Mandatory design rules
No secret value in a prompt, table or evidence artifact.
No retry of a non-idempotent external write without an explicit human decision.
No untrusted tool output may change workflow policy or approval rules.
No CI/CD result is treated as human approval.
No agent result is accepted without linked evidence.

Boundaries
No n8n installation or setup.
No Agents SDK, MCP server, queue or worker execution.
No network-enabled execution.
No production repository, deployment environment, credential or external write.
No automatic approval, merge, release or notification.

PASS criteria
  •     every state transition has an owner and evidence reference;
  •     run_id links the workflow state, agent result, CI/CD result and approval;
  •     agent orchestration and workflow orchestration are distinguished;
  •     retry/timeout/idempotency/compensation decisions are explicit;
  •     trust, sandbox, secrets and human-approval boundaries are visible;
  •     the design includes a stop path and a no-agent alternative;
  •     the packet contains no executable integration instruction or secret.
