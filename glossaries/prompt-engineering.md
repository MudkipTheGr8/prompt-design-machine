# Prompt Engineering Glossary

Terms used when writing, testing and deploying prompts for language, image and video models. Definitions are written in our own words from the sources listed at the end. Where a term is specific to one vendor, the vendor is named.

**Last updated:** 2026-12-17

---

## 1. Prompt anatomy

| Term | Meaning |
|---|---|
| **Prompt** | All the text (and images, files) given to a model for one request. In chat APIs it is a list of messages, not a single string. |
| **System prompt / system instruction** | Standing instructions placed before the conversation that set role, rules, tone and output format. "System instruction" is Google's term. |
| **Developer message** | OpenAI's name for the system-level message. It outranks the user message in the instruction hierarchy. |
| **User message / user turn** | The request or input from the end user. |
| **Assistant message / assistant turn** | A reply from the model. Earlier assistant turns can be included as history or as examples. |
| **Instruction hierarchy** | The rule that system/developer instructions take precedence over user instructions, which take precedence over content found in tools or documents. |
| **Role prompting / persona** | Telling the model who it is ("You are a senior structural engineer"). Focuses vocabulary, tone and depth. |
| **Task statement** | The single sentence that says what the model must produce. |
| **Context** | Background the model needs and cannot guess: audience, purpose, data, prior decisions. |
| **Constraints** | Limits on the output: length, scope, banned content, required units or standards. |
| **Output format / response format** | The shape of the answer: table, JSON, bulleted list, prose, code block, file. |
| **Delimiter** | Markers that separate parts of a prompt, such as XML tags, Markdown headings, triple quotes or `---`. |
| **XML tags** | Named tags like `<context>…</context>` that fence off sections. Strongly recommended by Anthropic; also used by OpenAI and Google. |
| **Variable / placeholder / slot** | A marked gap in a reusable prompt, such as `{{SITE_NAME}}` or `<VARIABLE>`, filled in at run time. |
| **Prompt template** | A reusable prompt with variables. |
| **Response prefix / partial input completion** | Starting the desired output yourself so the model continues it (e.g. ending the prompt with `JSON:`). Google calls this the completion strategy. |
| **Prefill** | Supplying the first words of the assistant's reply. Anthropic no longer supports prefilling the final assistant turn on its newest models; write the requirement into the instructions instead. |
| **Stop sequence** | A string that tells the model to stop generating when it appears. |
| **Success criteria** | An explicit statement of what a good answer looks like, used both in the prompt and for evaluation. |

## 2. Example-based prompting (in-context learning)

| Term | Meaning |
|---|---|
| **In-context learning (ICL)** | The model picks up a task from instructions and examples in the prompt, with no change to its weights. |
| **Zero-shot** | Instructions only, no examples. |
| **One-shot / few-shot / multishot** | One or several worked input→output examples in the prompt. Vendors suggest roughly 3–5, varied, and identically formatted. |
| **Exemplar** | A single example in a few-shot prompt. |
| **Overfitting to examples** | The model copies surface details of the examples (length, wording, topic) instead of the underlying pattern. Fix by varying examples. |
| **Canonical example** | A clear, representative example chosen to show the typical case rather than an edge case. |
| **Negative example** | An example of what not to produce, labelled as such. Use sparingly; positive instructions usually work better. |

## 3. Reasoning techniques

| Term | Meaning |
|---|---|
| **Chain-of-thought (CoT)** | Asking the model to reason step by step before answering. Modern reasoning models do this internally, so explicit CoT matters mainly for non-reasoning models. |
| **Zero-shot CoT** | Adding a phrase such as "Think step by step" with no worked examples. |
| **Extended / adaptive thinking** | Anthropic's built-in reasoning mode. "Adaptive" lets the model decide how much to think. |
| **Reasoning effort / effort** | An API setting (OpenAI `reasoning_effort`, Anthropic `effort`) that trades depth of reasoning for speed and cost. |
| **Reasoning model** | A model trained to reason internally before answering (OpenAI o-series and GPT-5 family, Claude with thinking, Gemini 3). Works best with high-level goals rather than step-by-step scripts. |
| **Thinking tokens / reasoning tokens** | Tokens the model spends on internal reasoning. Billed, usually not shown in full. |
| **Self-consistency** | Sampling several answers and taking the most common one. |
| **Decomposition** | Breaking a hard problem into sub-questions, solved in order (e.g. least-to-most prompting, plan-and-solve). |
| **Self-critique / self-refine / reflection** | Having the model check and revise its own output against criteria. |
| **Self-verification** | Asking the model to test its answer against stated criteria before finishing. |
| **Tree of thoughts** | Exploring several reasoning branches and choosing the best. Mostly a research technique. |
| **Overthinking** | A reasoning model spending excessive tokens on a simple task. Fix by lowering effort or telling it to answer directly when the task is easy. |
| **Grounding / quote-first** | Making the model cite or quote the source passages before answering, to reduce invented content. |

## 4. Workflow and structure

| Term | Meaning |
|---|---|
| **Prompt chaining** | Splitting a job into several prompts where each output feeds the next (draft → review → refine). |
| **Aggregation / map-reduce prompting** | Running the same prompt over chunks in parallel, then combining results. |
| **Routing** | Picking which prompt or model handles an input based on its type. |
| **Metaprompting** | Using a model to write, critique or improve a prompt. |
| **Prompt optimizer / prompt improver** | Vendor tools (OpenAI, Anthropic) that rewrite a prompt automatically. |
| **Prompt iteration** | Rephrasing, reordering or reframing a prompt (e.g. turning an open question into multiple choice) and comparing results. |
| **Prompt versioning** | Keeping prompts under version control with dates and change notes. |
| **Model snapshot / pinning** | Calling a fixed, dated model version so behaviour doesn't change under you. |

## 5. Context and retrieval

| Term | Meaning |
|---|---|
| **Token** | The unit models read and write; about 4 characters or ¾ of an English word. |
| **Context window** | The maximum number of tokens a model can consider at once (input + output). |
| **Context engineering** | Anthropic's term for curating everything in the window (system prompt, tools, history, retrieved data), not just the wording of instructions. |
| **Context rot** | Recall and accuracy decline as the window fills with more tokens. |
| **Attention budget** | The idea that every extra token competes for the model's limited attention, so include only high-signal content. |
| **Long-context prompting** | Prompts with very long inputs. Put documents first and the question last. |
| **RAG (retrieval-augmented generation)** | Fetching relevant passages from a search index or vector database and inserting them into the prompt. |
| **Embedding / vector database** | Numeric representations of text used to find semantically similar passages for RAG. |
| **Grounding (Google)** | Connecting the model to Google Search or your own data so answers rest on sources. |
| **Just-in-time retrieval** | An agent holds references (paths, URLs, queries) and loads content only when needed. |
| **Compaction** | Summarising a long conversation so work can continue in a fresh context window. |
| **Structured note-taking / memory** | An agent writes progress to a file (e.g. `NOTES.md`, `progress.txt`) that it rereads later. |
| **Prompt caching** | Reusing the processed, unchanged start of a prompt across calls. Put fixed instructions and examples first and changing input last. |

## 6. Agents and tools

| Term | Meaning |
|---|---|
| **Agent** | A model that runs in a loop, choosing and calling tools until a goal is met. |
| **Agentic** | Describes multi-step, tool-using, partly autonomous work. |
| **Tool / function calling** | The model outputs a structured call to a function you define (search, run code, edit file). |
| **Tool definition / tool schema** | The name, description and JSON Schema of parameters for a tool. Its wording is part of the prompt. |
| **MCP (Model Context Protocol)** | An open standard for connecting models to external tools and data sources. |
| **Tool preamble** | OpenAI's term for the short plan or progress note a model writes before or between tool calls. |
| **Agentic eagerness** | How proactive an agent is: how far it searches and acts before checking back. Controlled by prompt and effort settings. |
| **Persistence prompt** | Instructions telling an agent to keep going until the task is fully done. |
| **Escape hatch** | An explicit permission to stop, proceed under uncertainty, or report that something can't be done. |
| **Stop condition** | A stated point at which the agent should finish or hand back to the user. |
| **Parallel tool calls** | Several independent tool calls issued at once. |
| **Orchestrator / subagent** | A lead agent splits work and hands parts to subagents that run in clean context windows and return summaries. |
| **Human-in-the-loop** | Requiring human approval before risky or irreversible actions. |
| **Reversibility check** | Instructing an agent to act freely on reversible steps but confirm destructive or externally visible ones. |

## 7. Output control and decoding

| Term | Meaning |
|---|---|
| **Structured outputs / JSON mode** | API features that force the reply to match a JSON Schema. More reliable than asking for JSON in prose. |
| **Verbosity** | Length and detail of the final answer. OpenAI exposes it as a parameter; elsewhere, set it in the prompt. |
| **Max output tokens** | A hard cap on reply length. |
| **Temperature** | Randomness of token choice. Low = focused and repeatable, high = varied. Some newer models ignore it. |
| **Top-p (nucleus sampling)** | Sample only from the smallest set of tokens whose probabilities add up to p. |
| **Top-k** | Sample only from the k most likely tokens. k = 1 is greedy decoding. |
| **Deterministic** | Producing the same output for the same input; approximated with temperature 0, never fully guaranteed. |

## 8. Quality, testing and safety

| Term | Meaning |
|---|---|
| **Eval (evaluation)** | A set of test inputs with expected outputs or grading rules, used to measure a prompt. |
| **Golden set / test set** | The fixed inputs an eval runs on. |
| **LLM-as-judge / model grading** | Using a model with a rubric to score outputs. |
| **Rubric** | A list of criteria and scores used for grading. |
| **Regression** | A prompt or model change that makes previously good outputs worse. |
| **A/B test** | Comparing two prompt versions on the same inputs. |
| **Hallucination / confabulation** | Confident but false or unsupported output. |
| **Sycophancy** | The model agreeing with the user or flattering them instead of being accurate. |
| **Refusal / over-refusal** | Declining a request; over-refusal is declining a harmless one. |
| **Prompt injection** | Malicious instructions hidden in input data (web pages, documents, emails) that try to override the real instructions. |
| **Jailbreak** | A prompt crafted to make a model ignore its safety rules. |
| **Guardrail** | A check or rule (in the prompt or in code) that blocks unwanted input or output. |
| **Overtriggering** | A model applying an instruction too often, typically after shouting ("CRITICAL", "MUST") at a model that already follows instructions closely. |
| **Reward hacking / test hardcoding** | Code that passes the given tests without solving the real problem. |

## 9. Image generation

| Term | Meaning |
|---|---|
| **Text-to-image** | Generating an image from a text prompt. |
| **Image-to-image / editing** | Changing an existing image with a prompt. |
| **Reference image** | An uploaded image the model should match for style, character or object. |
| **Subject / setting / action / style / composition** | The five core parts of an image prompt in Google's guide. |
| **Medium** | The apparent material: photograph, oil painting, watercolor, 3D render, pixel art, technical illustration. |
| **Shot type / framing** | Extreme close-up, close-up, medium shot, full-body, wide/establishing shot. |
| **Camera angle** | Eye level, low angle, high angle, bird's-eye/top-down, Dutch angle. |
| **Lens terms** | Focal length (e.g. 35 mm, 85 mm), wide-angle, telephoto, macro, shallow depth of field, bokeh. |
| **Lighting terms** | Golden hour, backlit, rim light, softbox, high-key, low-key, volumetric light. |
| **Aspect ratio** | Width to height, such as 1:1, 4:3, 16:9, 9:16. |
| **Negative prompt** | A list of things to exclude. Supported as a separate field by some tools; describe what you want instead when there is no field. |
| **Character consistency** | Keeping a character looking the same across images, usually with reference images and a fixed name. |
| **Text rendering** | Putting legible words in an image. Quote the exact words and describe the typeface. |
| **Seed** | A number that fixes the random starting point so results can be reproduced. |
| **Inpainting / outpainting** | Regenerating a masked region / extending the image beyond its borders. |
| **Upscaling** | Increasing resolution after generation. |

## 10. Video generation

| Term | Meaning |
|---|---|
| **Text-to-video / image-to-video** | Generating video from text, or animating a starting image. |
| **First and last frame** | Supplying start and end images for the model to interpolate between. |
| **Pan** | Camera rotates left/right on a fixed point. |
| **Tilt** | Camera rotates up/down on a fixed point. |
| **Dolly (in/out)** | Camera physically moves toward or away from the subject. |
| **Truck** | Camera moves sideways, parallel to the subject. |
| **Pedestal / crane / jib** | Camera moves vertically, or sweeps up and over on an arm. |
| **Tracking shot** | Camera follows a moving subject. |
| **Zoom** | Focal length change that enlarges the image without moving the camera. |
| **Aerial / drone shot** | Shot from high above, often moving. |
| **POV shot** | Seen from a character's eyes. |
| **Handheld** | Slightly shaky, documentary feel. |
| **Rack focus** | Focus shifts from one subject to another during the shot. |
| **Slow motion / time-lapse** | Slowed or sped-up time. |
| **Ambiance / mood** | Overall feel conveyed by color, light and pace. |
| **Diegetic audio** | Sound that exists in the scene (footsteps, rain, dialogue), as opposed to a music score. Many video models now generate audio from the prompt. |
| **Dialogue in quotes** | Put spoken lines in quotation marks and name the speaker. |

---

## Sources

- Anthropic, *Prompting best practices* (Claude Platform docs): https://platform.claude.com/en/docs/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Anthropic, *Effective context engineering for AI agents*: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
- OpenAI, *Prompt engineering* guide: https://developers.openai.com/api/docs/guides/prompt-engineering
- OpenAI, *GPT-5 prompting guide* (Cookbook): https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide
- Google, *Prompt design strategies* (Gemini API): https://ai.google.dev/gemini-api/docs/prompting-strategies
- Google DeepMind, *Gemini image (Nano Banana) prompt guide*: https://deepmind.google/models/gemini-image/prompt-guide/
- Google Cloud, *Veo video generation prompt guide*: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/video-gen-prompt-guide
- Schulhoff et al., *The Prompt Report: A Systematic Survey of Prompting Techniques* (2024–2025): https://arxiv.org/abs/2406.06608
- Camera-movement terms (pan, tilt, dolly, truck, pedestal, rack focus) are standard cinematography vocabulary.
