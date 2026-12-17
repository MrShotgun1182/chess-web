## Context

The owner selected the full-width variant of the light RTL prototype. See documents/srs.md for the four destinations.

## Goals / Non-Goals

Deliver a responsive first visit and course comparison. Leave transactions and publishing tools outside this change.

## Decisions

- A read-only landing view calls a typed action for course options. Render both descriptions in Django so no browser request or database is required to switch modes.
- Use the designated hero at natural width with overlaid copy above 700px. Stack copy below it on smaller screens. Keep the two portraits in courses and profile.
- Use local licensed fonts, Tailwind and native browser controls. Enhance anchors with a collapsible menu and animated selection. Communicate pending data through accessible dialogs.
- Preserve the original image files under static assets. Keep admin and liveness routes unchanged.

## Risks / Trade-offs

Large source images can slow first paint. Prioritize the hero and lazy-load supporting photos. The approved prototype uses sample copy, so confirm biographical details before public launch.
