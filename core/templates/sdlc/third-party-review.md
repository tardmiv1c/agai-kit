<!-- Source: AI Software Engineering (book), book.txt lines 14828-14856,17363-17424. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: Third-party review gate form + resource review record

<!-- L14828-14856 -->
Fill in:
Provenance:
License:
Pinned version:
Instructions reviewed:
Model assumptions:
Permissions:
Sandbox:
Network:

Writes:
Destructive commands:
Dependencies:
Credentials:
Hidden delegation:
Expected evidence:
Stop conditions:
Disposable trial:
Decision:

Step 10. Human decision
Choose:
ACCEPT;
REVISE;
REJECT;
STOP.

<!-- L17363-17424 -->
E.4. OpenAI Agents SDK for Python
Field                                           Reviewed source-draft value
Name                                            OpenAI Agents SDK for Python
Category                                        Agent and multi-agent workflow framework
Canonical URL or repository                     https://github.com/openai/openai-
                                                agents-python

Owner or publisher                              OpenAI
License                                         MIT
Reviewed tag, release, or commit                v0.17.4 (release commit:
                                                6d5b888f6f57b8356398bea883b45172fec54b

Field                          Reviewed source-draft value
                               95)

Review date                    2026-07-17
Last verified date             2026-07-17
Supported products or models   Python applications that use OpenAI-
                               compatible or supported model providers.
                               Exact provider behavior depends on the
                               version.
Permissions                    It runs tools and handoffs defined by the
                               application. Permissions depend on the
                               configured tools, MCP servers, and sandbox
                               providers.
Network access                 It is usually required for model APIs and
                               any tools that use the network.
Filesystem writes              It may write traces, session state, generated
                               artifacts, or sandbox files, based on the
                               application configuration.
Dependency installation        Python package installation and optional
                               provider/sandbox dependencies.
Credential handling            API keys and provider credentials may be
                               required. Keep them outside prompts and
                               source files.
Delegation behavior            Supports agents, handoffs, and multi-agent
                               workflows.
Prompt-injection exposure      Tool outputs, retrieved content, MCP
                               results, and user content can contain
                               untrusted instructions.
Destructive-command exposure   This is possible when application tools can
                               change the shell, filesystem, cloud, or
                               repository.
Expected outputs               Agent results, tool calls, traces, handoff
                               records, and application-defined artifacts.
Evidence produced              Pinned release, source repository,
                               LICENSE, configuration, tests, trace
                               records, and review notes.
Sandbox recommendation         Use bounded tools and a disposable
                               workspace. Require approval for writes,
                               wider network access, and destructive
                               actions.
Stop conditions                Stop if tool permissions are wider than
                               documented, credentials can enter model-
                               visible context, or you cannot trace the
                               execution.
Review decision                PROVISIONAL INCLUDE — final
                               source acceptance required.
Notes                          Use as a framework example, not as a claim
                               that agent workflows are safe by default.
