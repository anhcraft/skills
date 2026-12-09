# Screen patterns

Use these patterns to choose which Astryx components to look up. Component names are catalog search terms. Confirm availability, composition, and props in the installed version.

## Choose components by job

- **Page and dialog regions.** Start with `Layout`, `LayoutHeader`, and `LayoutContent`. Use `HStack`, `VStack`, and `StackItem` to group content and control sizing. Look for `Section` for related content and `Center` for centered states. Use `Heading` and `Text` with an appropriate semantic heading structure.
- **Collections and records.** Use `Table` for comparable columns and `List` with `ListItem` for one row per record. Use `Grid` for genuinely visual collections such as media thumbnails. Use `MetadataList` with `MetadataListItem` for a single record's labeled values, `Avatar` with a fallback for identity, and `Timestamp` for dates. Specify a time zone when the exact time matters to the task. Check local guidance for `Badge`; the supplied example's Staff and Member badges were a project exception to its counts-only rule.
- **Navigation and actions.** Use `Link` for destinations and the app's existing router integration. Use `SideNav` and `SideNavItem` for sections. Consider `TabList` and `Tab` for peer panels. For filters on one results region, choose a selection control whose semantics match filtering. Use `Button` for visible action labels, `IconButton` for familiar compact actions, and `DropdownMenu` with `DropdownMenuItem` for grouped actions.
- **Icons.** For the Neutral theme, verify the symbol name in the Neutral icon set using the installed CLI and docs. Follow the configured icon set in other themes. Give icon-only controls names that identify the action and, when necessary, the item, such as “Edit store”. Make icons decorative when visible text already names the control. Use project brand assets where called for.
- **Forms and overlays.** Use `Field` to connect the control with its label, help, and validation. Look up `TextInput`, `NumberInput`, `Selector`, `FileInput`, and `Slider` as appropriate. Use `Dialog` with `DialogHeader` for modal work and `Lightbox` for supported media previews. Use `Markdown` for published Markdown and `RichTextEditor` with `RichTextEditorToolbar` for editing formatted content when the catalog supports them.
- **Feedback.** Use `Skeleton` to represent loading content, `EmptyState` for empty results, and a clear retry path for recoverable failures. Use distinct copy for an empty collection, no matches, and a failed fetch. Communicate pending saves where the save action occurs and preserve edited values on retry.

## Worked example: Store media

**Wide layout.** Align the page header, toolbar, and media grid to a shared content edge. Place **Store media** and **Upload media** on the first row at opposite ends. Put **All**, **Image**, and **Video** on the left of a separate browsing row, and **Sort by** on the right. Use the existing frame and a grid for thumbnails. Keep an active category apparent visually and to assistive technology.

**Narrow layout.** Let the title and upload action wrap when they stop fitting comfortably. Let sorting move below the categories when the toolbar wraps. Preserve title, upload, categories, sorting, and results in reading order. Keep the primary action visible, allow labels to grow, and check that neither the toolbar nor thumbnails cause page overflow.

**Key states.** Verify a populated grid, loading placeholders, an empty library, and a filter with no matches. For a recoverable upload error, retain valid input where the browser and upload flow allow it, state what failed, and give the user a retry path.

## State and framework integration

- Keep local interaction state near the owning UI. Use a reducer for related transitions when it simplifies a multistep flow. Derive display values from existing state and lift shared state to the nearest owner. Use URL search params for shareable filters, sorting, or pagination when the project supports them.
- Keep persisted records and authorization authoritative on the server. Use the project's existing data conventions and add client state infrastructure only for a demonstrated need.
- In a Next.js app, reuse the existing Astryx `LinkProvider` integration, route loading boundaries, metadata for public routes where required, and `next/image` where the project's optimization fits. Use the local progress provider and router wrapper if one is configured. For example, an app already using BProgress may route programmatic navigation through `@bprogress/next/app`.
