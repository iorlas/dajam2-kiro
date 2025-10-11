# Preface

We utilized spec-driven development - an approach where a detailed specification and implementation plan is built first, and then the agent works on those step by step. It is an evolution of planning mode, where tools do most of the context and prompt management themselves.

The team took a spec-driven development approach with MINIMAL involvement of developers in writing the code (goal - see how well agents perform on it's own in multi-layer approach)using 2 frameworks:
- Kiro (Claude Sonnet 4.5)
- SpecKit on Claude Code (Claude Sonnet 4.5)

The team has experience working with:
- VS Code Github Copilot + Beast Agent
- Cursor
- Claude Code
- SpecKit (Claude Code, VS Code Github Copilot)
- Qwen Code
- Kiro
- Amazon Q
- Aider
And many other systems and approaches.

Team decided to settle on a novel spec-driven approach using best performers so far based on real production experience of experts (Denis and Dmitry).

Yet, for expolration testing an additional tool was used - PlaywrightMCP led by respective agent to perform exploration and gap analysis based on tasks and requirements.

Start time: 11:00 Istanbul time
Environment: Greenfield
Stack: Python + FastAPI for backend; Vite + ReactJS + TailwindCSS for UI.

# Kiro

Model: Mix of Claude Sonnet 4.5, Claude Sonnet 4
Total: 150 credits spent

This tool and spec-driven development was prioritised as a first one.
Overall experience was quite nice, although slightly buggy.

A working, feature-complete product was achieved by 15:30 Istanbul time, hence it took approximately 4 hours to get it done. UI was nice, but a few gaps were found: 
- Issue with Display name being saved
- Sign in button placement
- Calculation of "last 7 days" didn't take into account previous days as a starting point
- Minor specification compliance gaps: absence of privacy page, 1 validatin issue
Additional UI improvements and bug fixes took additional 1-2 hours in and out, with a few large breaks.
- Missed requirement to work with PostgreSQL directly - picked up SQLite instead

One problem tho was quite critical: initially it was developed using SQLite. So, we had to migrate from SQLite to PostgreSQL which felt like an easy task, but it took 1.5 hour, 1 rollback, andadditional prompting to be done correctly.

Also, Kiro felt too rigid in terms of spec-drived development process, which limited flexibility of adapting to smaller changing without doing too much work.

# SpecKit

Model: Claude Sonnet 4.5
Total: 100 USD a month license 

This was a second priority. Overall result was nice, yet it got stuck with a few high time consuming issues: dependencies with psycopg2 vs 3, and pydantic models definitions (recursive references). It tool 2 hours to fix it up (in and out, with some breaks). After 2 hours, it continued to work successfuly, yet requested confirmations often. Also, it ate too much context window which required compacting, so it is better to granulate every session beyond phase - down to a smaller group of tasks

# Lessons Learned

- Overall, SpecKit felt like understoon requirements more precise than Kiro, yet struggled with implementation details, making some complex decisions, missing some linkage between pages, some functions. A few critical issues with dependencies, recursive type resolution, and unending stops to confirm the continuation.

- In this experiment, Kiro has been both faster and more precise, being able to deliver all of the features with minimal guidance. Spec-kit + CC required way more back and forth in the chat to resolve errors

- Some of the common errors we observed were components being implemented but not linked into the original application, some issues with routing (both specifying routes for backend and using correct URL for backend-frontend communication), as well as some features being forgotten (mostly specific to Spec-kit - e.g. deleting data). We consider to merge-in other novel agentic memory approaches to improve it.

- Spec-driven development addresses the core issue of AI-assisted SDLC - inconsistent outputs, even with similar prompts. Ideally, most of the code generated from the specifications should be similar every time. In the future, integrating these tools into SDLC should help reduce inconsistencies and hallucinations.
 
- This approach works better in greenfield projects, as generating code from specs is an easier task for LLMs than generating detailed specs (that generate the original code) from the code. Yet, more code we have generated, more complex it becomes because of transition from Greenfield to Brownfield

- For projects of similar size, spec-driven approach should be available to people with minimal technical background - fixing routing errors and similar small issues should be enough. Yet, sometimes agents could get stuck and it might take more than 40% of total implementation time to fix it up

- This approach is likely unfit for large projects, especially with legacy code, at the current stage.

- Large time sinks: bugs with dependencies, issues interacting with docker, high-precision unit tests, typing bugs.

- Control context window: SpecKit requires to split agent sessions further by reducing each task scope, while Kiro has large window and performed suspiciouly well with - it seems that they have provided larger window with their models. A large potential to use Claude Code Agents to improve SpecKit context window issue.

- PlaywrightMCP exploration testing also underperformed with gap analysis and acceptance testing. It was expected - since such MCP has issues with actual "vision" of what is going on.

# Ways to improve

In order to fix the errors, we would consider doing the following steps next time:

- Implement initial boilerplate & scaffolding to force the agent to use consistent structure and helpers across the project.
- Review generated tasks to make sure there's no room for interpretation - for example, technical decisions should be documented down to minor language versions etc.
- For now, with small errors, it can be faster to unblock the agent by fixing the error yourself than reprompting.
- If the task is incorrect, reverting and changing the spec should be considered as opposed to making the agent fix bugs.
- Use DevContainers or other sandboxed environment to ensure correct versions of other dependencies and simplify compatibility resolutions
- Don't rush - it makes more sense to do rollbacks (which is ideomatic in Spec-driven development) and adjusting specs/steering docs instead of improving the result