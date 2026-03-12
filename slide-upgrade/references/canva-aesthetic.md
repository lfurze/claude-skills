# Canva Aesthetic — Enhanced Design Patterns

These patterns go beyond the standard `html-slides` layouts. They create the bold, editorial, magazine-quality look associated with Canva, Pitch, and modern creative portfolios.

## Display Fonts (Google Fonts)

For the Canva aesthetic, **always use a bold condensed display font** for headings. Never use Inter for display type in this mode — Inter is fine for body text.

### Recommended Pairings (Display + Body)

| Style | Display Font | Body Font | Google Fonts Link |
|-------|-------------|-----------|-------------------|
| **Bold Editorial** | Bebas Neue | Inter | `family=Bebas+Neue&family=Inter:wght@300;400;500;600` |
| **Modern Impact** | Anton | DM Sans | `family=Anton&family=DM+Sans:wght@300;400;500;600` |
| **Clean Condensed** | Oswald | Source Sans 3 | `family=Oswald:wght@400;500;600;700&family=Source+Sans+3:wght@300;400;600` |
| **Heavy Punch** | Archivo Black | Archivo | `family=Archivo+Black&family=Archivo:wght@300;400;500;600` |
| **Creative Edge** | Syne | Syne | `family=Syne:wght@400;500;600;700;800` |
| **Geometric Bold** | Space Grotesk | Space Grotesk | `family=Space+Grotesk:wght@300;400;500;600;700` |
| **Magazine** | Playfair Display | Source Sans 3 | `family=Playfair+Display:wght@400;700;900&family=Source+Sans+3:wght@300;400;600` |
| **Tech Minimal** | Outfit | Outfit | `family=Outfit:wght@300;400;500;600;700;800` |
| **Neo Grotesque** | Manrope | Manrope | `family=Manrope:wght@300;400;500;600;700;800` |

Example `<link>` tag:
```html
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
```

## Canva-Style Theme Presets

### Bold Red (portfolio/personal branding)

```css
:root {
  --color-primary: #1a1a1a;
  --color-secondary: #666666;
  --color-accent: #C62828;
  --color-surface: #F5F5F5;
  --color-bg: #FAFAFA;
  --color-text: #1a1a1a;
  --color-text-light: #FFFFFF;
  --color-text-muted: #999999;
  --font-display: 'Bebas Neue', 'Anton', Impact, sans-serif;
  --font-body: 'Inter', system-ui, sans-serif;
}
```

### Electric Blue (project proposal/corporate bold)

```css
:root {
  --color-primary: #1a237e;
  --color-secondary: #5c6bc0;
  --color-accent: #304FFE;
  --color-surface: #E8EAF6;
  --color-bg: #FFFFFF;
  --color-text: #1a1a1a;
  --color-text-light: #FFFFFF;
  --color-text-muted: #9FA8DA;
  --font-display: 'Archivo Black', 'Anton', Impact, sans-serif;
  --font-body: 'Archivo', system-ui, sans-serif;
}
```

### Hot Yellow (creative/portfolio)

```css
:root {
  --color-primary: #1a1a1a;
  --color-secondary: #444444;
  --color-accent: #F9DC00;
  --color-surface: #FFF9C4;
  --color-bg: #F9DC00;
  --color-text: #1a1a1a;
  --color-text-light: #1a1a1a;
  --color-text-muted: #666600;
  --font-display: 'Oswald', 'Bebas Neue', Impact, sans-serif;
  --font-body: 'Source Sans 3', system-ui, sans-serif;
}
```

### Deep Black (dramatic/luxury)

```css
:root {
  --color-primary: #FFFFFF;
  --color-secondary: #AAAAAA;
  --color-accent: #F5F5F5;
  --color-surface: #1a1a1a;
  --color-bg: #0a0a0a;
  --color-text: #F5F5F5;
  --color-text-light: #FFFFFF;
  --color-text-muted: #666666;
  --font-display: 'Bebas Neue', Impact, sans-serif;
  --font-body: 'Inter', system-ui, sans-serif;
}
```

### Coral Gradient (trendy/startup)

```css
:root {
  --color-primary: #1a1a1a;
  --color-secondary: #555555;
  --color-accent: #FF6B6B;
  --color-accent-2: #FEC89A;
  --color-surface: #FFF5F5;
  --color-bg: #FFFFFF;
  --color-text: #1a1a1a;
  --color-text-light: #FFFFFF;
  --color-text-muted: #999999;
  --font-display: 'Syne', system-ui, sans-serif;
  --font-body: 'Syne', system-ui, sans-serif;
}
```

## Enhanced CSS Classes

Add these to the `<style>` block alongside the base template classes:

```css
/* ========== CANVA-STYLE DISPLAY TYPE ========== */
.display-mega {
  font-family: var(--font-display);
  font-size: 200px;
  font-weight: 800;
  line-height: 0.85;
  letter-spacing: -0.02em;
  text-transform: uppercase;
}
.display-lg {
  font-family: var(--font-display);
  font-size: 140px;
  font-weight: 800;
  line-height: 0.9;
  letter-spacing: -0.02em;
  text-transform: uppercase;
}
.display-md {
  font-family: var(--font-display);
  font-size: 96px;
  font-weight: 700;
  line-height: 0.95;
  letter-spacing: -0.01em;
  text-transform: uppercase;
}

/* ========== SLIDE NUMBERING ========== */
.slide-number {
  font-family: var(--font-display);
  font-size: 48px;
  font-weight: 400;
  color: var(--color-text-muted);
  letter-spacing: 0.05em;
}
.slide-number-large {
  font-family: var(--font-body);
  font-size: 96px;
  font-weight: 200;
  color: var(--color-text-muted);
  opacity: 0.3;
}

/* ========== HEADER BAR (persistent top nav) ========== */
.slide-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 32px 60px;
  font-family: var(--font-body);
  font-size: 13px;
  font-weight: 600;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--color-text-muted);
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  z-index: 2;
}

/* ========== HORIZONTAL RULES ========== */
.rule {
  width: 100%;
  height: 2px;
  background: currentColor;
  opacity: 0.15;
}
.rule-accent {
  width: 100%;
  height: 3px;
  background: var(--color-accent);
}
.rule-thick {
  width: 100%;
  height: 4px;
  background: currentColor;
}

/* ========== PHOTO SHAPES ========== */
.photo-circle {
  border-radius: 50%;
  overflow: hidden;
  aspect-ratio: 1;
}
.photo-arch {
  border-radius: 50% 50% 0 0;
  overflow: hidden;
}
.photo-rounded {
  border-radius: 24px;
  overflow: hidden;
}
.photo-border {
  border: 4px solid var(--color-primary);
}

/* ========== TAG / PILL ========== */
.tag {
  display: inline-block;
  padding: 8px 20px;
  border: 2px solid currentColor;
  border-radius: 100px;
  font-family: var(--font-body);
  font-size: 14px;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

/* ========== LABEL (small caps) ========== */
.label {
  font-family: var(--font-body);
  font-size: 13px;
  font-weight: 600;
  letter-spacing: 0.15em;
  text-transform: uppercase;
  color: var(--color-text-muted);
}

/* ========== CONTENT LIST (with rules) ========== */
.content-list {
  list-style: none;
  padding: 0;
  width: 100%;
}
.content-list li {
  padding: 20px 0;
  border-top: 2px solid rgba(0,0,0,0.1);
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 22px;
}
.content-list li:last-child {
  border-bottom: 2px solid rgba(0,0,0,0.1);
}
.content-list .list-label {
  font-family: var(--font-display);
  font-size: 24px;
  font-weight: 700;
  text-transform: uppercase;
}
.content-list .list-desc {
  font-family: var(--font-body);
  font-size: 18px;
  color: var(--color-secondary);
  text-align: right;
}

/* ========== ARROW ICON (decorative) ========== */
.arrow-down-right::after {
  content: '\\2198';
  font-size: 48px;
  position: absolute;
  bottom: 40px;
  right: 60px;
  color: var(--color-text-muted);
}
```

## Canva-Style Layout Patterns

### A. Hero Title (massive type fills slide)

Like the "WHO AM I?" and "THANK YOU" slides from Canva.

```html
<section class="slide" style="background: var(--color-bg);">
  <div class="slide-content" style="padding: 80px 100px; display: flex; gap: 60px; align-items: center;">
    <div style="flex: 1.2;">
      <h2 class="display-mega" style="color: var(--color-accent);">
        WHO<br>AM I?
      </h2>
    </div>
    <div style="flex: 0.8; display: flex; flex-direction: column; justify-content: center;">
      <p class="body" style="font-size: 20px; font-weight: 500; text-transform: uppercase; text-align: right; line-height: 1.6;">
        Body text goes here. Keep it tight, uppercase, right-aligned for contrast with the massive left heading.
      </p>
      <div style="width: 3px; height: 60px; background: var(--color-accent); align-self: flex-end; margin: 40px 0;"></div>
      <span class="slide-number" style="align-self: flex-end; font-size: 72px; color: var(--color-accent);">(1)</span>
    </div>
  </div>
</section>
```

### B. Colour Block with Header Bar

Like the yellow portfolio slides and blue project proposal.

```html
<section class="slide" style="background: var(--color-accent);">
  <div class="slide-header">
    <span>PRESENTATION TITLE</span>
    <span>CATEGORY</span>
    <span>ROLE / CREDIT</span>
  </div>
  <div class="slide-content" style="padding: 120px 100px 80px; display: flex; gap: 60px;">
    <div style="flex: 0.15;">
      <span class="slide-number" style="font-size: 64px; color: var(--color-primary);">03</span>
    </div>
    <div style="flex: 1;">
      <h2 class="display-lg" style="color: var(--color-primary); margin-bottom: 40px;">
        CORE SKILL
      </h2>
      <div class="grid-2" style="margin-top: 60px; gap: 24px;">
        <div>
          <h3 style="font-family: var(--font-display); font-size: 28px; font-weight: 700; text-transform: uppercase;">Branding &amp; Identity Design</h3>
        </div>
        <div>
          <h3 style="font-family: var(--font-display); font-size: 28px; font-weight: 700; text-transform: uppercase;">Creative Direction</h3>
        </div>
        <div>
          <h3 style="font-family: var(--font-display); font-size: 28px; font-weight: 700; text-transform: uppercase;">Digital &amp; Print Design</h3>
        </div>
        <div>
          <h3 style="font-family: var(--font-display); font-size: 28px; font-weight: 700; text-transform: uppercase;">Social Media Visuals</h3>
        </div>
      </div>
    </div>
  </div>
</section>
```

### C. Photo + Bold Text Overlap

Person or image with massive text behind/beside.

```html
<section class="slide" style="background: var(--color-bg);">
  <div class="slide-content" style="padding: 0; position: relative;">
    <!-- Massive text behind -->
    <div style="position: absolute; left: 60px; top: 50%; transform: translateY(-50%); z-index: 1;">
      <h2 class="display-mega" style="color: var(--color-accent); font-size: 220px; opacity: 1;">
        THANK<br>YOU.
      </h2>
    </div>
    <!-- Person image overlapping text -->
    <div style="position: absolute; right: 100px; bottom: 0; width: 600px; height: 90%; z-index: 2;">
      <img src="IMAGE_URL" style="width: 100%; height: 100%; object-fit: cover; object-position: top;" alt="">
    </div>
    <!-- Supporting text -->
    <div style="position: absolute; right: 80px; top: 80px; z-index: 3; max-width: 350px; text-align: right;">
      <p class="body" style="font-size: 18px; text-transform: uppercase; line-height: 1.6;">
        Supporting text positioned independently.
      </p>
    </div>
  </div>
</section>
```

### D. Full-Colour Section with Arch Photo

Like the blue "Introduction" slide.

```html
<section class="slide" style="background: var(--color-accent);">
  <div class="slide-content" style="padding: 80px 100px; position: relative;">
    <h2 class="display-lg text-light" style="margin-bottom: 40px;">
      Introduction
    </h2>
    <div class="tag" style="position: absolute; top: 80px; right: 100px; color: var(--color-text-light); border-color: var(--color-text-light);">01</div>
    <div style="display: flex; gap: 80px; flex: 1; align-items: center;">
      <div style="flex: 1; max-width: 550px;">
        <p class="body text-light" style="font-size: 22px; line-height: 1.7;">
          Body text with generous line height.
          Enough to convey the point without crowding the photo.
        </p>
      </div>
      <div class="photo-arch" style="flex: 0 0 400px; height: 500px;">
        <img src="IMAGE_URL" class="img-cover" alt="">
      </div>
    </div>
    <!-- Attribution line -->
    <div style="display: flex; gap: 16px; align-items: center; margin-top: auto;">
      <div class="tag" style="color: var(--color-text-light); border-color: var(--color-text-light);">Name Here</div>
      <span class="body text-light" style="font-size: 18px;">Role or Title</span>
    </div>
  </div>
</section>
```

### E. Content List with Rules

Like the "My Creative Flow" slide — structured content with horizontal separators.

```html
<section class="slide" style="background: var(--color-bg);">
  <div class="slide-content split">
    <!-- Left: image (40%) -->
    <div style="width: 40%; height: 100%; overflow: hidden;">
      <img src="IMAGE_URL" class="img-cover" alt="">
    </div>
    <!-- Right: content list (60%) -->
    <div style="width: 60%; padding: 80px 80px; display: flex; flex-direction: column; justify-content: center;">
      <h2 class="display-md" style="color: var(--color-accent); margin-bottom: 40px;">
        MY CREATIVE<br>FLOW.
      </h2>
      <ul class="content-list">
        <li>
          <span class="list-label">Step One Title</span>
          <span class="list-desc">Brief description of this step.</span>
        </li>
        <li>
          <span class="list-label">Step Two Title</span>
          <span class="list-desc">Brief description of this step.</span>
        </li>
        <li>
          <span class="list-label">Step Three Title</span>
          <span class="list-desc">Brief description of this step.</span>
        </li>
      </ul>
    </div>
  </div>
</section>
```

### F. Photo Grid with Text Overlay

Multiple photos with bold heading and text positioned over a colour band.

```html
<section class="slide" style="background: var(--color-accent);">
  <div class="slide-header" style="color: rgba(255,255,255,0.6);">
    <span>PRESENTATION TITLE</span>
    <span>CATEGORY</span>
    <span>CREDIT</span>
  </div>
  <div class="slide-content" style="padding: 100px 80px; display: flex; gap: 40px; align-items: center;">
    <div style="flex: 0.15;">
      <span class="slide-number" style="font-size: 64px;">07</span>
    </div>
    <div style="flex: 1;">
      <h2 class="display-lg" style="margin-bottom: 32px;">CLIENTS &amp;<br>COLLABORATIONS</h2>
      <p class="body" style="max-width: 500px; font-size: 20px; line-height: 1.6;">
        Description text goes here.
      </p>
    </div>
    <div style="flex: 0.8; display: flex; flex-direction: column; gap: 20px;">
      <div class="photo-border photo-rounded" style="height: 280px;">
        <img src="IMAGE_1" class="img-cover" alt="">
      </div>
      <div class="photo-border photo-rounded" style="height: 280px;">
        <img src="IMAGE_2" class="img-cover" alt="">
      </div>
    </div>
  </div>
</section>
```

### G. Stats with Bold Numbers

Big numbers with dramatic scale difference between number and label.

```html
<section class="slide bg-dark">
  <div class="slide-content centered" style="gap: 60px;">
    <h2 class="label" style="color: var(--color-accent); letter-spacing: 0.2em; font-size: 16px;">BY THE NUMBERS</h2>
    <div style="display: flex; gap: 120px; align-items: baseline;">
      <div style="text-align: center;">
        <div style="font-family: var(--font-display); font-size: 160px; font-weight: 800; color: var(--color-accent); line-height: 1;">87%</div>
        <div class="label" style="margin-top: 16px; color: var(--color-text-light);">Adoption Rate</div>
      </div>
      <div style="text-align: center;">
        <div style="font-family: var(--font-display); font-size: 160px; font-weight: 800; color: var(--color-accent); line-height: 1;">3x</div>
        <div class="label" style="margin-top: 16px; color: var(--color-text-light);">Productivity</div>
      </div>
      <div style="text-align: center;">
        <div style="font-family: var(--font-display); font-size: 160px; font-weight: 800; color: var(--color-accent); line-height: 1;">42%</div>
        <div class="label" style="margin-top: 16px; color: var(--color-text-light);">Confidence</div>
      </div>
    </div>
  </div>
</section>
```

### H. Closing with Arrow Motif

```html
<section class="slide" style="background: linear-gradient(135deg, var(--color-accent), color-mix(in srgb, var(--color-accent) 60%, black));">
  <div class="slide-content centered" style="position: relative;">
    <h2 class="display-mega text-light" style="font-size: 180px;">
      LET'S<br>WORK<br>TOGETHER
    </h2>
    <div style="margin-top: 40px; display: flex; gap: 24px; align-items: center;">
      <span class="body text-light" style="font-size: 20px; opacity: 0.8;">email@example.com</span>
      <span class="body text-light" style="font-size: 20px; opacity: 0.5;">|</span>
      <span class="body text-light" style="font-size: 20px; opacity: 0.8;">@handle</span>
    </div>
    <div style="position: absolute; bottom: 40px; right: 60px; font-size: 48px; color: rgba(255,255,255,0.3);">&#8600;</div>
  </div>
</section>
```

## Design Tips

1. **Alternate backgrounds** — never have two consecutive slides with the same background colour. Cycle between: white, accent colour, dark, surface colour.
2. **Use the display font aggressively** — if the heading is under 80px, it's probably too small for a Canva-style deck.
3. **Slide numbers add polish** — even if the content doesn't need them, `01`, `02`, `03` in a corner says "designed, not default."
4. **Limit body text** — if you have more than 3 sentences on a slide, split it into two slides.
5. **Full-bleed images** — don't put images in boxes with margins. Let them touch at least one edge of the slide.
6. **Contrast in type weight** — pair ultra-bold display (800-900) with light body (300-400) for dramatic contrast.
7. **Colour as structure** — use background colour changes to signal new sections, not just divider slides.
