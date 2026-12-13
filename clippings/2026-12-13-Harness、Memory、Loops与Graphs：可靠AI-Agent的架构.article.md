# Harness, Memory, Loops & Graphs: The Architecture of Reliable AI Agents（X Article 全文）

- Source: https://x.com/bubbubbdex/status/2129596721445454323
- Article: https://x.com/i/article/2129562293901889536
- Author: bubbdex (@bubbubbdex)
- Posted: 2026-12-06 23:19 北京时间
- Captured: 2026-12-13 20:47 北京时间（用户手动归档；同一链接重复粘贴，只处理一次）
- 说明：正文取自 X API 的 `article.plain_text`。`get_posts_by_id` 只返回了标题，`get_posts_by_ids` 才返回全文。plain_text 中的空行对应原文的代码块、表格、图或嵌入帖；其中 12 个代码块/表格按前文引导语放回原位，其余 2 个放在文末附录。图和嵌入帖的内容未返回，以〔〕标出。

---

How to design agents that preserve context, coordinate work, recover from failures, and produce results you can verify.

An agent can pass its tests and still miss the task. It can produce the right answer from stale information. It can recover from a timeout by repeating an action that already succeeded.

These failures are difficult to fix through prompting alone because they involve more than the model’s next decision. They involve the environment, the state of the work, the quality of the checks, and the rules governing what happens next.

Whether you work with ChatGPT, Claude, or Grok Bot, delegating longer tasks makes those surrounding mechanisms part of the workflow.

The practical question is how to turn a request into a sequence of actions whose progress you can inspect, whose failures you can recover from, and whose result you can accept.

That requires several connected pieces:

| Component | Responsibility |
|---|---|
| **Contract** | Defines the intended outcome, constraints, and acceptance conditions |
| **Harness** | Provides tools, execution boundaries, context delivery, and observation |
| **Memory and state** | Preserve the knowledge and decisions needed across steps and sessions |
| **Loops** | Use evidence to guide corrections and decide when to stop |
| **Graphs** | Organize dependencies, handoffs, parallel work, and transitions |
| **Recovery** | Reconciles saved progress with what actually happened |
| **Verification** | Establishes whether the result satisfies the contract |
| **Learning** | Improves future runs through tested changes to the system |

These are responsibilities, not a requirement to adopt eight separate services. A small implementation might use one agent, a few files, a test runner, and a script. More demanding work may justify a durable workflow engine and separate execution environments.

The architecture should grow in response to failures you can identify.

Consider a running example: an agent receives a report that some users cannot sign in. It must investigate the problem, prepare a fix, verify the affected behavior, update the relevant documentation, and produce a pull request.

The interesting question is what allows that work to remain coherent when the first explanation is wrong, the session ends, or a tool returns an ambiguous result.

1. Start with a contract the system can evaluate

“Fix the login issue” leaves several important decisions unresolved.

Which behavior is incorrect? Which behavior must remain unchanged? May the agent modify the authentication schema? Does completion mean a patch exists, the tests pass, or the reported failure has been reproduced and eliminated?

A useful contract makes those distinctions explicit.

```yaml
objective:
  Existing users can sign in regardless of email capitalization.

constraints:
  - Preserve the public API.
  - Do not change the database schema.
  - Preserve existing SSO behavior.

acceptance:
  - Reproduce the reported failure before changing production code.
  - The reproduction passes after the fix.
  - Relevant authentication and SSO checks pass.
  - The final diff contains only changes necessary for this issue.

delivery:
  - Pull request with evidence and unresolved limitations.
```

This is enough structure to guide work without prescribing every edit.

Overly detailed contracts can become another source of failure. A file list written before investigation may exclude the actual cause. An implementation plan can accidentally become more authoritative than the desired behavior.

Separate requirements from working hypotheses.

> 〔此处原文有图、流程图或嵌入帖，API 的 plain_text 未返回其内容〕

Requirements define what must be true. Hypotheses describe how the agent currently expects to achieve it. The system should permit hypotheses to change while preserving the requirements.

When a proposed solution would change the requirements, the agent has reached a decision boundary. That boundary should be visible rather than silently absorbed into a revised plan.

The contract also needs a definition of incomplete work. A blocked run, a budget-limited run, and a successful run are different outcomes. Reporting all three as “finished” destroys useful information.

2. Build a harness that makes the work observable

The harness is the runtime around the model: the mechanisms that deliver context, execute tool calls, apply permissions, record events, and expose results.

A good harness makes useful actions straightforward and important failures visible.

For the login issue, the agent needs more than repository access. It needs a reproducible environment, a way to run the application, a way to exercise the affected login path, and output that distinguishes an application failure from a broken test setup.

If the database never started, a failed authentication test says little about the proposed fix.

Tool interfaces should preserve that distinction:

```json
{
  "status": "environment_failure",
  "step": "start_test_database",
  "reason": "port_unavailable",
  "checks_executed": 0
}
```

Compare this with a generic “command failed” response. The structured result gives the agent evidence for choosing the next action.

The same principle applies to successful calls. A useful response identifies what happened, which resource was affected, and how the result can be checked.

Tools that create resources should return resource identifiers. Tools that modify files should expose the relevant changes. Tools that run checks should preserve exit codes, failures, and enough diagnostic context to investigate them.

Summarization helps manage context, but it must retain the evidence needed for the next decision. Store full logs separately and return a concise result with a reference to them.

Permissions belong in this runtime as well. A written instruction can communicate intent, but an execution boundary must enforce restrictions that need to hold even when the model makes a mistake.

If the agent must not modify production data, its environment should not contain credentials that allow it to do so.

3. Separate context, memory, state, and history

These terms are often treated as interchangeable. They serve different purposes.

Context is what the model receives for its current decision.

Memory is retained knowledge that may be useful across tasks.

Task state records where a particular piece of work stands.

Event history records what happened during execution.

For the login investigation:

| Information | Appropriate home |
|---|---|
| Authentication architecture and conventions | Maintained documentation |
| Current failing reproduction | Task state and test artifact |
| Rejected hypothesis and supporting evidence | Decision record |
| Commands executed and their results | Event history |
| Current deployment configuration | Live source, queried when needed |
| Files relevant to the next edit | Current context |

The context window is a working view of these sources. It should not become their only storage location.

A durable task record might contain:

```yaml
phase: implement

confirmed:
  - Password login fails for mixed-case email input.
  - The affected account exists.

rejected:
  - hypothesis: Account lookup fails because of whitespace.
    evidence: Whitespace-only variation passes the reproduction.

next:
  - Inspect normalization at the authentication service boundary.

unverified:
  - SSO behavior after the proposed change.
```

The rejected hypothesis matters because restarting an investigation from the same initial evidence often produces the same first idea.

However, saving every observation creates a different problem. Old assumptions become difficult to distinguish from confirmed facts, and retrieval supplies more material than the model can use.

Useful memory needs scope, provenance, and a way to become obsolete.

> 〔此处原文有图、流程图或嵌入帖，API 的 plain_text 未返回其内容〕

A repository convention may remain valid for months. A claim about the current deployment can expire within minutes. A decision about one issue should not automatically become a global rule.

For shared task state, define ownership. A coordinator can own the current summary while workers return proposed updates. At larger scale, use versioning or transactional updates to prevent concurrent writes from silently replacing each other.

> 〔此处原文有图、流程图或嵌入帖，API 的 plain_text 未返回其内容〕

A shared file is sufficient only while its update discipline is sufficient.

4. Design loops around evidence

A corrective loop has a simple shape:

```
Produce → Check → Interpret failure → Correct → Check again
```

Its quality depends on the check and on the information carried into the next attempt.

“Try harder” contains little useful feedback.

“The mixed-case password login passes, but the SSO callback now rejects an existing session” identifies both progress and a regression.

Every loop should define:

The outcome it is pursuing.

The actions it may take.

The evidence used to assess progress.

The feedback supplied after failure.

The conditions under which it stops.

There are three common stopping conditions.

Success: the required evidence satisfies the acceptance conditions.

Budget: the run reaches an explicit limit on time, attempts, or spending.

Stall: repeated attempts stop producing useful progress.

These outcomes should remain distinct in the final report.

Progress is not always a falling error count. A single remaining failure may be more important than ten resolved warnings. During investigation, rejecting a plausible hypothesis can be meaningful progress even though no test has changed.

Choose progress measures that fit the phase of work.

For implementation, passing acceptance checks and a stable regression suite may be useful. For research, new relevant evidence and resolved contradictions may be better signals.

When a loop stalls, reconsider something beyond the immediate output: the diagnosis, the environment, the task decomposition, or the adequacy of the check.

> 〔此处原文有图、流程图或嵌入帖，API 的 plain_text 未返回其内容〕

Repeatedly asking the same agent to repair the same artifact with the same evidence is rarely a useful escalation strategy.

5. Use graphs to make dependencies explicit

A graph describes units of work and the relationships between them.

For the login issue:

```
Investigate
    ↓
Reproduce
    ↓
Implement
    ↓
Verify ──failure──→ Implement
    ↓
Prepare delivery
    ↓
Approval
```

Some stages can contain parallel work. Tests, type checks, and independent static checks may run concurrently when the environment supports it.

Other stages genuinely depend on prior results. A reliable regression test requires an understanding of the failure. A final delivery summary depends on the actual verification outcome.

> 〔此处原文有图、流程图或嵌入帖，API 的 plain_text 未返回其内容〕

Before parallelizing work, inspect both data dependencies and side effects.

Two tasks may not consume each other’s output, yet still interfere because they modify the same file, use the same database, or require exclusive access to a browser session.

> 〔此处原文有图、流程图或嵌入帖，API 的 plain_text 未返回其内容〕

A useful dependency review asks:

What information does this task require?

What resources does it read or modify?

What must remain stable while it runs?

Handoffs should carry a compact work package:

> 〔此处原文有图、流程图或嵌入帖，API 的 plain_text 未返回其内容〕

Passing the entire conversation forces the next worker to reconstruct current intent from abandoned ideas and superseded instructions.

Pass authoritative artifacts and relevant decisions instead.

A graph also needs an explicit rule for combining results. Does every branch need to succeed? Can an optional branch fail while the run continues? What happens if one worker never returns?

Those are workflow decisions. They should not be invented after the failure occurs.

6. Return failed units without destabilizing successful work

Suppose implementation produces three changes: a normalization fix, a regression test, and a documentation update.

The documentation check fails because it describes behavior the patch does not provide.

Sending all three artifacts back for a broad rewrite creates unnecessary uncertainty. The correct code and test may change even though neither caused the rejection.

A targeted return should include:

```yaml
unit: authentication-documentation
verdict: rejected

reason:
  The text claims that stored email values are rewritten.
  The implementation only normalizes lookup input.

evidence:
  - documentation-reference
  - implementation-reference

scope:
  - Correct the behavioral description.
  - Preserve the verified implementation and regression test.
```

Scope is a default boundary, not a command to ignore a genuine shared cause.

If investigation shows that the failure originates in an upstream assumption, the workflow should invalidate the affected downstream results and revisit that assumption.

This is where explicit dependencies pay off. They identify which previous conclusions remain usable after a change.

After local correction, verify the assembled result again. Independently correct components can still disagree at their boundaries.

7. Treat recovery as reconciliation

A checkpoint records what the system believed at a particular moment. Recovery must establish what is true now.

Suppose the agent asks a tool to create a pull request. The request succeeds, but the connection fails before the response arrives.

The saved state says “creation requested.” The external system already contains the pull request.

Blindly retrying can create a duplicate.

For actions with external effects, distinguish:

```
Planned → Submitted → Confirmed
                 ↘ Outcome unknown
```

An unknown outcome requires reconciliation: query the external system using a stable identifier, determine whether the action occurred, and continue from the observed result.

Where supported, use idempotency keys. Otherwise, build an operation-specific way to find and reconcile previous attempts. A simple existence check may still race with another concurrent run, so important guarantees should be enforced by the system that owns the resource.

Recovery also needs to account for change.

Since the checkpoint:

The branch may have advanced.

A human may have edited the artifact.

Credentials may have expired.

A previously verified source may have changed.

The acceptance criteria may have been revised.

A restart should validate the assumptions required for the next action.

This is why durable state should reference artifact versions and evidence, rather than merely recording “verification passed.” A pass applies to a particular artifact under particular conditions.

8. Make verification independent enough to be meaningful

Verification connects the work back to the contract.

It usually needs several forms of evidence:

| Verification type | What it can establish |
|---|---|
| **Structural checks** | Required fields, valid schemas, permitted file changes |
| **Behavioral checks** | The relevant workflow produces the expected outcome |
| **Integration checks** | Components work together under specified conditions |
| **Source checks** | Claims are supported by the cited material |
| **Judgment-based review** | Ambiguities, omissions, and tradeoffs against an explicit rubric |

Each has limits.

A source link does not establish that the source supports the claim. A passing test establishes behavior within the conditions it exercises. A screenshot can demonstrate visible state while missing a broken interaction.

Having Claude review a patch produced with ChatGPT, or asking Grok Bot to check another agent’s output, can add a useful perspective. The reviewer still needs explicit acceptance criteria and access to evidence; switching tools does not automatically make the review reliable.

“Does this patch satisfy each acceptance criterion?” is more actionable than “Review the quality.”

Independence matters, too. If the same actor can freely rewrite the implementation, acceptance criteria, and final verdict, the evaluation can drift toward whatever is easiest to pass.

> 〔此处原文有图、流程图或嵌入帖，API 的 plain_text 未返回其内容〕

That does not mean existing tests must never change. Tests can encode outdated requirements. Such changes should be explicit and reviewed against the intended behavior.

For consequential workflows, keep critical acceptance checks outside the executor’s unrestricted control.

Finally, bind approval to the artifact that was checked. If the code changes after verification, the previous verdict may no longer apply.

9. Place human decisions where they change the outcome

Human involvement is most useful when the system reaches a decision that requires authority, unresolved intent, or acceptance of meaningful risk.

Routine preparation can usually proceed before that point.

An agent can investigate an issue, prepare a patch, run checks, and assemble a review package before requesting approval to release it.

The approval request should contain:

The exact proposed action.

The artifact or version being approved.

Evidence supporting it.

Remaining uncertainty.

Expected consequences and available recovery options.

Model confidence can be one input, but it should not substitute for this evidence.

The consequences of error matter more: what could be affected, how quickly a mistake would be detected, and whether the action can be reversed.

A single final approval is appropriate only when earlier actions remain inside the already authorized scope. Some workflows contain multiple consequential boundaries.

The objective is to make necessary decisions easy to assess and avoid interruptions that add no information.

10. Turn operational evidence into tested improvements

A system improves when observed failures lead to changes that reduce future failures.

That requires a separate loop:

```
Collect runs
    ↓
Identify recurring failure
    ↓
Establish likely cause
    ↓
Propose a targeted change
    ↓
Evaluate against representative cases
    ↓
Adopt or reject
```

The improvement might belong in a tool, a check, a document, a permission boundary, or the workflow itself.

If an agent repeatedly misunderstands a tool response, a clearer interface may help more than another instruction. If workers consistently overlap, task ownership may need revision. If a reviewer misses a class of defects, its rubric or evidence may be inadequate.

Avoid turning every incident into a permanent rule.

A local workaround can damage unrelated tasks. A rule introduced for one model or environment may become unnecessary later.

Record why a rule exists and which cases justify it. When the system changes, test whether the rule still earns its cost.

> 〔此处原文有图、流程图或嵌入帖，API 的 plain_text 未返回其内容〕

Useful evaluation includes both failures the change should fix and successful cases it must preserve.

Measure accepted outcomes, human repair effort, runtime, and cost across complete runs. A cheaper model call is not necessarily a cheaper finished task, and a faster workflow is not necessarily a better one if it increases review burden.

Changes to permissions, checks, and acceptance rules deserve particular care because they alter the mechanisms used to judge the system itself.

11. Build the smallest complete system first

A practical starting point is:

```
One task contract
One agent
A reproducible environment
A durable task record
A bounded correction loop
A verification command
A delivery artifact with evidence
```

This already covers a substantial amount of useful work.

Add parallel workers when the task contains sufficiently independent units. Add durable orchestration when interruptions and long waits justify it. Add specialized review when it catches failures that existing checks miss.

Each component should address a failure you can describe and produce an improvement you can observe.

For the login issue, the resulting architecture looks like this:

> 〔此处原文有图、流程图或嵌入帖，API 的 plain_text 未返回其内容〕

The harness governs execution across the workflow. Task state preserves current progress and decisions. Event history records what happened. Recovery reconciles incomplete actions. Evaluation uses completed runs to test improvements.

The model supplies reasoning inside this structure: interpreting evidence, proposing explanations, choosing tools, and producing artifacts.

The implementation will differ across ChatGPT, Claude, and Grok Bot. In each case, the workflow must preserve decisions, expose failures, and make the result verifiable.

> 〔此处原文有图、流程图或嵌入帖，API 的 plain_text 未返回其内容〕

The standard for delegation is concrete: when a run succeeds, you can see why the result is acceptable; when it fails, you can identify what remains unresolved; and when it resumes, it can continue without asking you to reconstruct the work.


---

## 附：API 返回的其余代码块/图示文本（位置无法从 plain_text 确定）

```yaml
objective: Verify the authentication fix.
artifact: commit-or-diff-reference
criteria: acceptance-contract-reference

known_limitations:
  - Production identity provider is unavailable in this environment.

requested_output:
  - Verdict for each criterion.
  - Evidence references.
  - Unverified behavior.
```

```
Contract
   ↓
Investigate → Reproduce → Implement
                              ↓
                           Verify
                         ↙        ↘
                  Correct          Prepare delivery
                     ↑                    ↓
                     └────────       Approval
```

## 附：文章中嵌入的帖子（entities.posts，位置不明）

- https://x.com/swyx/status/2128724609763877013 — @swyx：Deep Dive on Grok Bot 1.0（Lauren Tan 与 mattyp 在 AI Engineer CODE 的演示，约 63 分钟视频；未观看）
- https://x.com/adocomplete/status/2128638993021710526 — @adocomplete：Advent of Claude 2026 Day 3，Managed Agents 的 Outcomes（beta）：交给会话一份评分标准，由独立评分器按标准打分并把意见退回，直到通过或用完次数
- https://x.com/karpathy/status/1937902205765607626 — @karpathy：支持用「context engineering」代替「prompt engineering」
