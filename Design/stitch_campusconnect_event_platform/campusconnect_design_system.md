---
name: "CampusConnect Design System"
description: "A crisp, high-trust collegiate dashboard system pairing Dark Navy Blue and White surfaces with vibrant Purple accents and geometric typography."
---

## Overview

CampusConnect is a centralized college event management platform for Crestwood Institute of Technology, connecting Students, Event Organizers, and Admins in one cohesive web application. The visual language balances institutional authority with approachable campus energy: Dark Navy Blue navigation anchors, clean white card surfaces with subtle shadows, and purposeful Purple accents for primary actions and active states.

## Colors

The palette pairs **Dark Navy Blue** (`#0F1E3D` / `#00061A`) and **White** (`#FFFFFF` / `#FBF8FC`) as the primary structural foundation, with **Vibrant Purple** (`#712EDD`) as the interactive accent for CTAs, active tabs, and highlights. Functional status colors (green for approved/registered, amber for pending/waitlist, red for rejected/error) remain strictly separate from brand accents.

```yaml
colors:
  navy-anchor: "#0F1E3D"
  on-navy-anchor: "#FFFFFF"
  navy-muted: "#9DABD1"
  purple-tint: "#F7EDFF"
  on-purple-tint: "#3F008D"
  success: "#15803D"
  on-success: "#FFFFFF"
  success-container: "#DCFCE7"
  on-success-container: "#14532D"
  warning: "#B45309"
  on-warning: "#FFFFFF"
  warning-container: "#FEF3C7"
  on-warning-container: "#78350F"
  light:
    primary: "#00061A"
    on-primary: "#FFFFFF"
    primary-container: "#0F1E3D"
    on-primary-container: "#FFFFFF"
    secondary: "#712EDD"
    on-secondary: "#FFFFFF"
    secondary-container: "#EBDDFF"
    on-secondary-container: "#250059"
    error: "#BA1A1A"
    on-error: "#FFFFFF"
    error-container: "#FFDAD6"
    on-error-container: "#93000A"
    background: "#F5F3F6"
    on-background: "#1B1B1E"
    surface: "#FBF8FC"
    surface-dim: "#DBD9DC"
    surface-bright: "#FFFFFF"
    surface-container-lowest: "#FFFFFF"
    surface-container-low: "#F5F3F6"
    surface-container: "#EFEDF0"
    surface-container-high: "#EAE7EB"
    surface-container-highest: "#E4E2E5"
    on-surface: "#1B1B1E"
    surface-variant: "#E2E2EB"
    on-surface-variant: "#45464E"
    outline: "#75777F"
    outline-variant: "#C5C6CF"
  dark:
    primary: "#B8C6EE"
    on-primary: "#22304F"
    primary-container: "#0F1E3D"
    on-primary-container: "#D9E2FF"
    secondary: "#D3BBFF"
    on-secondary: "#3F008D"
    secondary-container: "#5B00C5"
    on-secondary-container: "#EBDDFF"
    error: "#FFB4AB"
    on-error: "#690005"
    error-container: "#93000A"
    on-error-container: "#FFDAD6"
    background: "#131316"
    on-background: "#E4E2E5"
    surface: "#131316"
    surface-dim: "#131316"
    surface-bright: "#39393C"
    surface-container-lowest: "#0E0E10"
    surface-container-low: "#1B1B1E"
    surface-container: "#1F1F22"
    surface-container-high: "#292A2C"
    surface-container-highest: "#343437"
    on-surface: "#E4E2E5"
    surface-variant: "#45464E"
    on-surface-variant: "#C5C6CF"
    outline: "#8F9098"
    outline-variant: "#45464E"
```

## Typography

A three-role geometric system: **Wix Madefor Display** brings crisp architectural authority to page titles, KPI figures, and section headings; **Instrument Sans** delivers high-legibility neo-grotesque clarity for body copy, form labels, and table cells; and **Red Hat Mono** handles student IDs, event codes, and tabular numeric metrics. Apply `tabular-nums` to all KPIs, participant counts, dates, and table figures.

```yaml
typography:
  display-lg:
    fontFamily: "Wix Madefor Display"
    fontSize: 36px
    fontWeight: 700
    lineHeight: 44px
    letterSpacing: -0.5px
  display-lg-mobile:
    fontFamily: "Wix Madefor Display"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 34px
    letterSpacing: -0.25px
  headline-lg:
    fontFamily: "Wix Madefor Display"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 34px
    letterSpacing: -0.3px
  headline-md:
    fontFamily: "Wix Madefor Display"
    fontSize: 22px
    fontWeight: 600
    lineHeight: 28px
    letterSpacing: -0.2px
  headline-sm:
    fontFamily: "Wix Madefor Display"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: 0px
  title-lg:
    fontFamily: "Instrument Sans"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 22px
    letterSpacing: 0px
  title-md:
    fontFamily: "Instrument Sans"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0px
  body-lg:
    fontFamily: "Instrument Sans"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0px
  body-md:
    fontFamily: "Instrument Sans"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0px
  body-sm:
    fontFamily: "Instrument Sans"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
    letterSpacing: 0.1px
  label-lg:
    fontFamily: "Instrument Sans"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 18px
    letterSpacing: 0.1px
  label-md:
    fontFamily: "Instrument Sans"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 0.2px
  label-sm:
    fontFamily: "Instrument Sans"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 14px
    letterSpacing: 0.3px
  mono-md:
    fontFamily: "Red Hat Mono"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 18px
    letterSpacing: 0px
```

## Layout & Spacing

Desktop uses a persistent 256px Dark Navy Blue left sidebar (`#0F1E3D`) paired with a 64px sticky white top navigation bar and a fluid main content area (`max-w-[1440px]`). On tablet and mobile (`< 1024px`), the sidebar collapses into an off-canvas slide-over drawer triggered from the top bar, multi-column KPI and event grids collapse cleanly to 2-column or 1-column stacks, and data tables scroll horizontally inside rounded containers. Spacing follows a strict 4px/8px grid.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section: 32px
  page-margin: 24px
```

## Elevation & Depth

Hierarchy relies on crisp tonal separation (`#F5F3F6` canvas background beneath `#FFFFFF` cards) reinforced by subtle 1px `outline-variant` borders (`#C5C6CF` at low opacity) and soft, diffused ambient shadows (`shadow-sm` for resting cards, `shadow-md` for hover states and modals). No heavy drop shadows, no glassmorphism blurs, and no decorative gradient fills.

## Shapes

Dashboard cards use `16px` (`rounded-lg`) corners, event posters and nested containers use `12px` (`rounded-md`), buttons and form inputs use `8px` (`rounded`), and status badges/pills use `9999px` (`rounded-full`).

```yaml
rounded:
  sm: 4px
  DEFAULT: 8px
  md: 12px
  lg: 16px
  xl: 24px
  full: 9999px
```

## Motion & Micro-interaction

Interactions feel crisp and immediate. Button hovers, role-switcher dropdowns, and card elevation transitions resolve in `150ms` with `ease-out`, while modals and slide-over drawers enter in `220ms`. Animate only `transform`, `opacity`, and `color`; respect `prefers-reduced-motion`.

```yaml
motion:
  state-change:
    duration: 150ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 220ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 150ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
```

## Voice & Content Strategy

Copy is direct, collegial, and action-oriented. Use sentence case for page titles and table headers, and clear verb phrases for primary actions (`Register for Event`, `Create Event`, `Approve Event`, `Export CSV`). Dates use `MMM D, YYYY` (e.g., `Oct 18, 2026`), times use `h:mm A` (`6:00 PM`), and student IDs use `CIT-XXXX` monospace format.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Modal** → `@components/modal.html` — `modal-standard`, `modal-alert`, `modal-drawer`
- **Table** → `@components/table.html` — `table-standard`, `table-interactive`, `table-selectable`
