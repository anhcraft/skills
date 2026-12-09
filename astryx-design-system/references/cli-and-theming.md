# CLI and theming

Read this when setting up an app, selecting a template, using an unfamiliar API, changing the theme, or verifying a build.

## Use the installed catalog

Run commands from the app package or through the workspace command that resolves its dependencies. Examples below use pnpm. Use the project's package manager and runner.

```sh
pnpm exec astryx --help
pnpm exec astryx search "<query>"
pnpm exec astryx component <Name>
pnpm exec astryx docs
```

Use command-specific help to confirm arguments and availability. Prefer the installed catalog, package types, and local examples for APIs. If dependencies are missing, use the repo's documented setup when in scope. If the CLI is still unavailable, use installed types or version-matched official docs and record any check you could not run. For a one-off lookup without a local CLI, use the scoped `@astryxdesign/cli` package at the appropriate version when fetching is in scope. The unscoped name passed to `npx` can resolve to a different package. [Astryx CLI](https://astryx.atmeta.com/docs/cli)

## Set up or scaffold

- For an app that uses the core stylesheets, check the app entry for `@astryxdesign/core/reset.css` and `@astryxdesign/core/astryx.css` in that order. Follow the installed setup guide and load shared styles once. Reuse the existing theme, style pipeline, and framework providers.
- Where supported, run `pnpm exec astryx build "<screen idea>"` for a template recommendation and a list of missing pieces. Use `pnpm exec astryx template <name> <path>` to scaffold a new screen after confirming the target. Keep the frame, gaps, and padding while replacing sample content. Review generated file changes before integrating them.
- Use `pnpm exec astryx template <Block>` to inspect a block where supported. When editing an existing screen, use the existing page structure and adapt only the regions the task touches. Consult `pnpm exec astryx docs layout` before changing a frame. If a command or suitable template is unavailable, use the project's closest established frame and the installed layout components.
- Confirm JSX contracts with `component <Name>`. Astryx components may use `label` where other libraries use children, `is*` or `has*` props for flags, and documented value/change pairs for inputs. Check each component's callback signature and its controlled or uncontrolled behavior.

## Customize the theme

- Use props for a local variant, tokens for a local style the component does not expose, and the theme for shared changes across part instances or a subtree. Choose token names from the installed theme. Use theme spacing, colors, radii, and typography wherever the system provides them.
- Use Astryx layout primitives for spacing and alignment. Preserve native markup that supplies semantics or required browser behavior. Check custom CSS, utility classes, and StyleX against the app's installed styling integration before adopting template code that uses them. Read `docs styling-overview` when available.
- Change palettes, density, fonts, corners, and repeated component-part styles through the theme system. Extend an imported theme in code where supported and use `Theme` when the project deliberately scopes an alternate theme to a region. Prefer theme tokens over global CSS overrides.
- Check `docs theme` and the installed CLI help before using the experimental editor. In versions that support it, the workflow starts with `experimental theme editor new <name> --like neutral`. Use the editor's `set` command for a specific setting or `how "<change>"` to locate a component part. Confirm the command it proposes against the installed version. Follow the app's theme wiring or use `theme add <name>` where supported. Inspect component previews using the editor's `show <name> --png` path where available and open the generated images. Also inspect the affected screens in the running app, including interaction states and contrast.

## Check the built output

Check `pnpm exec astryx doctor --help` for your version's validation options. Where supported, run `pnpm exec astryx doctor --built <dir>` after a successful app build. Pass the directory produced by the target app's build configuration. Review the findings, fix applicable issues, and rerun Doctor. If the built check is unavailable, use the available equivalent and report the gap.
