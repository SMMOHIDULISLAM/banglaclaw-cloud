# Bangla Claw Agent Studio

In Bangla Claw, ask “Make an agent for bank reconciliation” or “ব্যাংক হিসাব মিলানো ও জার্নাল যাচাই করার এজেন্ট তৈরি করো”. The host model maps the request to registered skills. It calls the existing run_local_skill MCP tool with agent-create, agent-test, then agent-run when given operational inputs. A configured host model may charge for chat. The local factory itself uses no external API or Bytez service.

## Run without a model

From the repository root, run `python -m studio` with Python 3.10+ (Windows: `py -3 -m studio`). Keep the terminal open. The app binds to a random loopback port and opens your browser. Name an agent, select one or more skills, then create it. Replace the example inputs, run a skill or test all sample cases. Advanced JSON overrides the form while expanded. Save profile downloads configuration only. To import a profile from chat, save the inner agent object as JSON and choose Import profile. Do not put this file in the studio root unless you want to lock the app to that profile.

Download agent app produces a ZIP with the shared Python runtime, selected profile, examples and local UI. Extract it before opening Start.cmd on Windows or running `python3 -m studio` from its folder. No cloud service, installer or API key is required. Stop with Ctrl+C. Use in a trusted single-user session. The running exported server restricts dispatch to the selected skills. Anyone who controls the files can edit them. The ZIP is not a security sandbox. No inputs, results or environment keys are bundled. Use fictional data for trials.

## Local tool contract

Pass each object below as arguments to run_local_skill. In a shell, pipe the inner payload as JSON into `python -m adapters.local_runtime --run agent-create`, substituting the corresponding name for each operation.

```json
{"name":"agent-create","payload":{"name":"Ledger assistant","skills":["bank-reconciliation","journal-validation"]}}
```

```json
{"name":"agent-test","payload":{"agent":{"version":1,"name":"Ledger assistant","skills":["bank-reconciliation","journal-validation"]}}}
```

```json
{"name":"agent-run","payload":{"agent":{"version":1,"name":"Ledger assistant","skills":["bank-reconciliation","journal-validation"]},"skill":"bank-reconciliation","payload":{"currency":"BDT","book_balance":"100","statement_balance":"100"}}}
```

An agent is a reusable, versioned selection of tools. The host supplies language understanding. Exported forms work deterministically, one skill at a time. Drafts and plans remain previews. Catalog entries cannot execute. The factory does not train models, install dependencies, run autonomously or control physical devices. Profiles contain no memory or credentials. Synthetic checks exercise input handling without confirming external service availability.

## Adding skills

Register a reviewed handler via executors.local, expose its mode and metadata, supply an example in studio/examples.json and a skills/NAME/SKILL.md definition with triggers. Add its module to the explicit ZIP file list if needed. Review any new handler for side effects before including it in sample tests. Run the Python suite and test an exported app. An image build adds missing name-based triggers to legacy container copies only. Existing triggers and repository originals are preserved.
