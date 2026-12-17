# Prompt Design Machine

A private library of detailed, polished prompts for tasks in any discipline: geology, geophysics, computer and civil engineering, game design, web design, and more. Each prompt uses the correct terminology of its field.

## Layout

```
prompts/
  geology/
  geophysics/
  computer-engineering/
  civil-engineering/
  game-design/
  web-design/
  general/        # prompts that don't fit one field
templates/
  prompt-template.md
```

Add a new folder under `prompts/` for any new discipline (lowercase, hyphenated).

## Saving a prompt

1. Copy `templates/prompt-template.md` into the right discipline folder.
2. Name it after the task, e.g. `prompts/geophysics/seismic-refraction-survey-plan.md`.
3. Fill in the sections and commit.
