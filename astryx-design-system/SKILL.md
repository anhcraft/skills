---
name: astryx-design-system
description: Build, edit, review, or troubleshoot Astryx design system UI when Astryx is requested or the target React app uses @astryxdesign/core. Covers templates, responsive layouts, components, icons, theme tokens, accessibility, and browser verification.
---

# Astryx design system

Use this workflow for Astryx UI work, including new screens, changes to existing screens, and visual or interaction reviews.

## Identify the target app

- Read the applicable project instructions, including any generated Astryx guidance. In a monorepo, locate the package that owns the screen. Check its dependencies, Astryx imports, app shell, active theme, nearby screens, and package scripts.
- Treat a request to adopt Astryx, an Astryx dependency or import used by the target app, or project instructions naming Astryx as the UI system as evidence that this workflow applies. If the app uses another system and the user did not request Astryx adoption, follow its existing conventions.
- Use the project's installed CLI and version. Consult [CLI and theming](references/cli-and-theming.md) for setup, version checks, unavailable commands, theme changes, and Doctor.

## Build or edit the screen

1. **Plan the layout at two widths.** Identify the primary task, action, and content. Define the header, tools, and content at wide and narrow widths. Keep their edges aligned and preserve reading and keyboard order as groups wrap. Check long labels and crowded toolbars at the intended widths.
2. **Choose the frame.** For a new screen, use the installed CLI's build recommendation and scaffold a fitting template when available. Keep its structural frame and spacing. For an existing screen, preserve its shell and work inside its regions. Check the installed layout docs before changing template structure.
3. **Check the catalog for each major region.** Look up the component APIs and examples before coding. Start with Astryx layout, navigation, form, overlay, and feedback patterns. Use semantic native elements when their browser behavior or semantics are needed. See [Screen patterns](references/screen-patterns.md) for component choices and a responsive media example.
4. **Apply the active theme.** Start with documented component props, then theme tokens. Use the app's existing style integration. Put shared changes to component appearance, spacing, and colors in the theme. For an icon, verify its name in the configured set. Use visible labels for primary or unfamiliar actions and an accessible name for every icon-only action.
5. **Finish the interaction.** Render the loading, empty, error, and success states that apply. Keep pending feedback near the affected controls and preserve input when a submission can be retried. Check semantic structure, keyboard operation, focus, labels, and validation as you implement.

## Verify through the app

- Use the project's relevant lint, formatting, type, and build scripts. Run Astryx Doctor on the actual build output when the installed version supports it. Resolve applicable findings and rerun the check.
- Open the real route through a normal entry point at narrow and wide widths. Exercise its primary action, key feedback states, keyboard flow, and focus behavior. Use the [verification checklist](references/verification.md) for browser checks and handoff details.

For reviews, trace the affected route and report findings with the observed behavior, location, and a project-appropriate fix. State which checks depend on an unavailable CLI, build, or browser.
