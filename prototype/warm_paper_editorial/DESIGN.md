---
name: Warm Paper Editorial
colors:
  surface: '#ffffff'
  surface-dim: '#dcd9d9'
  surface-bright: '#fcf9f8'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f6f3f2'
  surface-container: '#f0eded'
  surface-container-high: '#eae7e7'
  surface-container-highest: '#e5e2e1'
  on-surface: '#1b1b1b'
  on-surface-variant: '#424753'
  inverse-surface: '#313030'
  inverse-on-surface: '#f3f0ef'
  outline: '#727785'
  outline-variant: '#c2c6d5'
  surface-tint: '#005bc1'
  primary: '#0059bd'
  on-primary: '#ffffff'
  primary-container: '#2a72de'
  on-primary-container: '#fffdff'
  inverse-primary: '#adc6ff'
  secondary: '#506352'
  on-secondary: '#ffffff'
  secondary-container: '#d0e5cf'
  on-secondary-container: '#546756'
  tertiary: '#815200'
  on-tertiary: '#ffffff'
  tertiary-container: '#a1690c'
  on-tertiary-container: '#fffcff'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#d8e2ff'
  primary-fixed-dim: '#adc6ff'
  on-primary-fixed: '#001a41'
  on-primary-fixed-variant: '#004494'
  secondary-fixed: '#d3e8d2'
  secondary-fixed-dim: '#b7ccb7'
  on-secondary-fixed: '#0e1f12'
  on-secondary-fixed-variant: '#394b3b'
  tertiary-fixed: '#ffddb6'
  tertiary-fixed-dim: '#feb95b'
  on-tertiary-fixed: '#2a1800'
  on-tertiary-fixed-variant: '#643f00'
  background: '#fcf9f8'
  on-background: '#1b1b1b'
  surface-variant: '#e5e2e1'
  canvas: '#f7f4ed'
  surface-subtle: '#eceae4'
  ink-primary: '#1c1c1c'
  ink-secondary: '#5f5f5d'
  ink-caption: '#8c8a85'
  border-hairline: '#eceae4'
  border-interactive: '#4a4741'
  sage-pale: '#ced4b8'
  forest: '#224228'
  gold-soft: '#ddaa61'
typography:
  headline-xl:
    fontFamily: Plus Jakarta Sans
    fontSize: 34px
    fontWeight: '600'
    lineHeight: 42px
    letterSpacing: -0.02em
  headline-xl-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 28px
    fontWeight: '600'
    lineHeight: 36px
    letterSpacing: -0.015em
  headline-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  title-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 17px
    fontWeight: '600'
    lineHeight: 24px
  body-lg:
    fontFamily: Inter
    fontSize: 17px
    fontWeight: '400'
    lineHeight: 26px
  body-md:
    fontFamily: Inter
    fontSize: 15px
    fontWeight: '400'
    lineHeight: 22px
  body-sm:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 18px
  label-lg:
    fontFamily: Inter
    fontSize: 15px
    fontWeight: '600'
    lineHeight: 20px
  label-md:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '500'
    lineHeight: 18px
  label-sm:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: '600'
    lineHeight: 14px
    letterSpacing: 0.04em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  gutter: 1rem
  margin: 1.25rem
  space-xs: 0.25rem
  space-sm: 0.5rem
  space-md: 1rem
  space-lg: 1.5rem
  space-xl: 2rem
---

## Brand & Style

This design system embodies a calm, humanist, and restorative mobile healthcare companion. Engineered specifically for individuals balancing demanding daily pressures, fatigue, and posture strain, the UI creates an analog, serene environment reminiscent of a thoughtfully curated physical journal or wellness editorial rather than a demanding medical tracker.

Drawing inspiration from Oura’s quiet, scientific restraint and Lovable's tactile paper aesthetic, the interface balances precision with profound psychological safety:
- **Tone & Mood:** Warm, grounded, dignified, non-judgmental, and contemplative.
- **Key Philosophy:** Zero guilt and zero punitive UI cues. Missed sessions, fatigue, and pauses are treated as neutral, natural facts. Red alert treatments, jarring warnings, and aggressive numeric pressures are intentionally eliminated.
- **Design Movement:** Warm Paper Editorial Minimalism. Surface hierarchy relies on an analog cream foundation, ink-inspired typography, subtle hairline borders, and tactile full-pill interactive elements with generous 48px touch targets.

## Colors

The color system establishes a soothing, low-stress optical baseline. The core resting canvas is set to warm cream parchment (`#F7F4ED`), preventing eye fatigue in both morning and late-night usage contexts.

### Color Roles & Guidelines
- **Primary Interactive (`#2A72DE`):** Oura-inspired focused blue. Reserved strictly for primary confirmation CTAs, key progress completions, and active navigational anchor moments. It is never used for decorative fills.
- **Secondary Accent (`#5C6F5D`):** Gentle sage olive. Applied to posture metrics, recovery milestones, and restorative routine tags.
- **Tertiary Accent (`#AF751B`):** Warm burnished gold. Reserved for streak milestones and gentle time-spent indicators.
- **Neutral / Ink Foundation (`#1C1C1C`):** Organic charcoal ink. Delivers deep, legible contrast without the harsh optical vibration of pure `#000000`.
- **Secondary & Caption Inks (`#5F5F5D`, `#8C8A85`):** Calm secondary values for contextual hints, metadata, and timestamps.
- **Strict Prohibition of Red:** Never use red (`#FF0000` or saturated crimson) for missed workouts, skipped days, or incomplete targets. Use calm neutral charcoal states (`#5F5F5D`) or soft olive tags (`#5C6F5D`) paired with factual text (e.g., "다음에 하기", "쉰 날").

## Typography

The typographic hierarchy balances modern editorial clarity with approachable Korean and Latin letterforms. Headings utilize **Plus Jakarta Sans** for soft, humanist proportions, while body and UI labels rely on **Inter** (pairing smoothly with Pretendard in local Korean rendering environments) to ensure high legibility at micro scales.

### Typographic Principles
- **Weight Restraint:** Limit weights primarily to `400` (Regular), `500` (Medium), and `600` (Semi-Bold). Avoid harsh heavy black weights (`700+` or `900`) to preserve an understated editorial voice.
- **Leading & Breathing Room:** Generous line heights (`1.4` to `1.55`) eliminate vertical clutter in routine instructions and multi-line session reflections.
- **Korean Localization Nuance:** For Korean text, avoid word-level breaks (`word-break: keep-all`) to maintain clean sentence structure across mobile screen widths.

## Layout & Spacing

The layout is built upon an 8-point base rhythm optimized for single-hand mobile operation and generous editorial breathing room.

### Layout System
- **Mobile Fluid Frame:** The content canvas features horizontal margins of `20px` (`1.25rem`), expanding to a maximum readable width of `480px` on larger devices and foldable viewports.
- **Card Gutter & Separation:** Stacked content cards and status tiles maintain a vertical gap of `16px` (`space-md`). Section groups maintain `24px` to `32px` of clear open cream canvas rather than heavy divider rules.
- **Touch Targets:** All primary buttons, quick-log meal chips, navigation items, and list actions strictly observe a minimum physical touch target of `48px × 48px`.

## Elevation & Depth

Visual separation in this system rejects heavy drop shadows, skeuomorphic bevels, or high-contrast dark elevation models in favor of warm, bordered paper layering.

### Depth Rules
- **Flat Surface Tiering (Level 0):** Primary background rests on `#F7F4ED`. Primary functional cards rest on pure `#FFFFFF` bounded by a crisp, quiet 1px hairline border (`#ECEAE4`).
- **Tactile Pressed Inset (Primary Dark Buttons):** Interactive buttons and chips utilize subtle top/bottom micro-insets (`rgba(255,255,255,0.18) 0px 0.5px 0px inset, rgba(0,0,0,0.15) 0px 1px 2px`) to evoke physical paper embossing.
- **Modal Sheets & Overlays:** Bottom sheets and time selection drawers elevate over a translucent tinted scrim (`rgba(28, 28, 28, 0.35)`), maintaining a 1px border (`#ECEAE4`) along the upper perimeter with zero harsh lateral drop-shadowing.
- **Focus States:** Keyboard and accessibility focus rings use a diffused 3px ring in `#2A72DE` with 35% opacity.

## Shapes

The geometric personality blends soft rectangular surfaces with purposeful full-pill interactive elements.

### Curvature Guidelines
- **Cards & Surface Containers:** Standard radius is set to `12px` to `16px`, providing an organic, friendly outline without feeling playful or juvenile.
- **Interactive Action Pills (`rounded-full` / `9999px`):** Primary action triggers (`[운동 시작]`, `[5분 루틴 바로 하기]`), status filters, and category tags are rendered as full pills.
- **Inner Form Controls:** Text input containers and quick selection tiles utilize an `8px` to `10px` soft corner radius to complement container structures.

## Components

### 1. Buttons
- **Primary Action (Dark Pill):** Full pill (`9999px`), background `#1C1C1C`, label text `#FFFFFF` (15px, weight 600), minimum height 48px. Features a micro top inset highlight.
- **Accent Action (Oura Blue Pill):** Background `#2A72DE`, text `#FFFFFF`, used exclusively for high-intent primary flows (e.g., launching an active exercise session).
- **Secondary Outline Button:** Background transparent or `#FFFFFF`, border `1px solid #4A4741`, text `#1C1C1C`.
- **Text Button / Inline Action:** Zero background, color `#5F5F5D`, underlined or accompanied by a subtle right arrow icon (e.g., `[이번 주는 바빠요]`).

### 2. Bottom Navigation Bar
- Fixed bottom mobile container with `#FFFFFF` or `#F7F4ED` surface and a `1px` top border (`#ECEAE4`).
- Exactly 3 menu items: **오늘** (Daily Home), **운동하기** (Routines & Workouts), **이번 주** (Weekly Review).
- **Active State:** Solid icon fill, Semi-Bold weight (`600`), `#1C1C1C` ink color, and a persistent 2px solid horizontal marker bar beneath the label.
- **Inactive State:** Outlined stroke icon, Regular weight (`400`), `#8C8A85` ink color.

### 3. Cards & Content Tiles
- Base background `#FFFFFF` on `#F7F4ED` page canvas.
- Perimeter border: `1px solid #ECEAE4`. Border radius: `14px`.
- Padding: `20px` internal padding with structured content hierarchy:
  - Small category eyebrow (`label-sm`, `#8C8A85`).
  - Card title (`headline-md`, `#1C1C1C`).
  - Supportive contextual message (`body-md`, `#5F5F5D`).

### 4. Chips & Selection Filters
- Filter chips (5분, 10분, 20분; 가볍게, 보통, 힘차게) use a pill shape (`9999px`) with 36px height.
- Inactive: Background `#FFFFFF`, border `1px solid #ECEAE4`, text `#5F5F5D`.
- Active: Background `#1C1C1C`, border `1px solid #1C1C1C`, text `#FFFFFF`.

### 5. Input Fields & Quick Sheets
- Inputs set on `#FFFFFF` with `1px solid #ECEAE4` resting borders, shifting to `1.5px solid #2A72DE` on active interaction.
- Meal logging (`먹은 것 남기기`) and condition tracking (`오늘 몸 상태`) employ single-tap selectable tiles (e.g., "자주 먹는 것" pills and 1~5 score buttons) to ensure completion within 5 to 10 seconds.