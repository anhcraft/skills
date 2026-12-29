# Personal Agent Skills

I use this repository to share reusable skills for Codex and Claude Code. The collection starts with frontend workflows and will grow as I add skills for other tasks.

## Available skills

- [Privacy Audit](privacy-audit/SKILL.md) reviews code and configuration for EU GDPR and California CCPA risks. It defaults to the full repository and supports Git diff reviews. [Offline legal texts and attribution](privacy-audit/references/laws/SOURCES.md) ship with the skill. See [refresh instructions](privacy-audit/references/maintenance.md) for updates.

- [Astryx Design System](astryx-design-system/SKILL.md) covers the installed Astryx CLI, components, theme tokens, responsive layouts, accessibility, and browser verification. It includes a responsive media screen example.
- [Frontend Foundations](frontend-foundations/SKILL.md) covers responsive layout, overflow, typography, color and contrast, forms, focus, and interaction feedback. It applies the guidance through the project's existing components and styling conventions.

## Install and use

### From a Git repository

Run the Skills CLI from the project where you want to use the skill. It requires Node.js 22.20 or later. [Skills CLI](https://github.com/vercel-labs/skills#install-a-skill)

With npm.

```sh
npx skills add anhcraft/skills --skill privacy-audit -a codex
npx skills add anhcraft/skills --skill privacy-audit -a claude-code

npx skills add anhcraft/skills --skill frontend-foundations -a codex
npx skills add anhcraft/skills --skill frontend-foundations -a claude-code

npx skills add anhcraft/skills --skill astryx-design-system -a codex
npx skills add anhcraft/skills --skill astryx-design-system -a claude-code
```

With pnpm. [pnpm dlx documentation](https://pnpm.io/cli/dlx)

```sh
pnpm dlx skills add anhcraft/skills --skill privacy-audit -a codex
pnpm dlx skills add anhcraft/skills --skill privacy-audit -a claude-code

pnpm dlx skills add anhcraft/skills --skill frontend-foundations -a codex
pnpm dlx skills add anhcraft/skills --skill frontend-foundations -a claude-code

pnpm dlx skills add anhcraft/skills --skill astryx-design-system -a codex
pnpm dlx skills add anhcraft/skills --skill astryx-design-system -a claude-code
```

Choose the command for your agent and skill. Add `-g` to install for your user across projects.

If your Codex installation includes `$skill-installer`, you can also ask Codex to install a skill by passing its GitHub folder URL, for example `$skill-installer https://github.com/OWNER/REPO/tree/BRANCH/frontend-foundations`. [Codex skill installer example](https://developers.openai.com/blog/designing-delightful-frontends-with-gpt-5-4)

### Manual installation

Copy the entire folder for the skill you want, including any files under `references/`, into the appropriate directory. For example, a project-local Codex installation puts Frontend Foundations at `.agents/skills/frontend-foundations/SKILL.md`.

- **Codex.** Use `.agents/skills/` in your project or `~/.agents/skills/` for personal use across projects. Invoke a skill by typing `$frontend-foundations` or `$astryx-design-system` in your prompt. [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)
- **Claude Code.** Use `.claude/skills/` in your project or `~/.claude/skills/` for personal use across projects. Invoke a skill with `/frontend-foundations` or `/astryx-design-system`. [Claude Code skills](https://code.claude.com/docs/en/skills)

## Upstream references

Frontend Foundations draws on Vercel's Web Design Guidelines, Anthropic's Frontend Design skill, and Jakub Krehel's skills. Those upstream repositories are pinned as Git submodules under `vendor/`. To populate them in an existing checkout, run this from the repository root.

```sh
git submodule update --init -- vendor/vercel-labs/agent-skills vendor/anthropics/skills vendor/jakubkrehel/skills
```

The submodules are only needed to browse the upstream material locally. Check the applicable upstream license before reusing vendored material. [Vercel Web Design Guidelines](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines) · [Anthropic Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) · [Jakub Krehel's skills](https://github.com/jakubkrehel/skills)

## Contributing

Corrections, clearer examples, and new skills for recurring workflows are welcome.

1. Edit the relevant skill or add a top-level folder with a `SKILL.md`. Use a lowercase, hyphenated folder name and match it in the frontmatter's `name` field. Write a `description` that says what the skill does and when to use it.
2. Keep the main workflow in `SKILL.md` and link to supporting details with relative paths. Credit any upstream material you use and update the skills list if you add or rename a skill.
3. Install the skill locally and try a representative task. Check that the skill can be invoked and that its linked files resolve. Include the prompt you used, the agent you tried it with, and what you verified in your pull request.
