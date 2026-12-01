# Screen Movie — ember and electric glass

## Overview

A cinematic, black-on-black showroom for a creative tool or tightly focused product. Bold white grotesk headlines and a floating glass toolbar feel native and tactile, while cobalt and orange light give the page a sense of spectacle. The reading experience is airy, alternating short blocks of centered copy with large, closely framed views of the product at work.

### Essentials

- Headlines are packed like title cards: white Inter Display at 80px/1 for the promise, 60px/1 for chapters and 40px/1 inside feature panels, all bold with -0.05em tracking.
- The default landing screen makes an app-sized object feel monumental: a 100px dark badge above a centered 800px copy stack, under a 704px floating glass toolbar. For a product without an app icon, make a lit tile carrying one simple product glyph.
- Conversion is a white rounded rectangle, not a lozenge: 52px high with 20px corners in the body, 33px high with 8px corners in the toolbar and footer.
- Color behaves like stage lighting: leave most of the scroll black or #141414; concentrate cold blue and hot orange along curved edges at the opening, conversion moments and footer. A short gold star strip gives proof its own color cue.
- Product detail looks like a camera close-up: set an oversized working view into a clipped 1120px graphite panel with 30px corners, swapping sides or placing it above the caption. If there is no interface, show one real output or mechanism at the same scale.
- The footer ends in scenery, not a rule: a nearly rail-wide ghost wordmark at 10% opacity disappears behind blue-and-orange illuminated terrain; rebuild the terrain with layered SVG ridges if there is no rendered art.

## Colors

### Accent

| Name | Value | Token | Roles | Use |
| --- | --- | --- | --- | --- |
| Ember | `#ff6200` | `--color-ember` | accent | Hot light at a rim, not a button fill. |
| Cyan | `#00bfff` | `--color-cyan` | accent | Cool outer glint. |
| Cobalt | `#1245ff` | `--color-cobalt` | accent | Saturated blue shoulder of the cold light. |
| Oxide | `#d92b00` | `--color-oxide` | accent | Warm shoulder behind the hot rim. |

### Neutral

| Name | Value | Token | Roles | Use |
| --- | --- | --- | --- | --- |
| Title white | `#ffffff` | `--color-white` | text, action | High-contrast headings and action fills. |
| Black stage | `#000000` | `--color-canvas` | background, text | Continuous backdrop and action ink. |
| Quiet row | `#0d0d0d` | `--color-soft-row` | surface | White at 5% over black, for FAQ disclosures. |
| Graphite | `#141414` | `--color-graphite` | surface | Content panels and card decks. |
| Smoke chip | `#1a1a1a` | `--color-smoke-chip` | surface | White at 10% over black; translucent pills and offer controls. |
| Icon bed | `#232323` | `--color-icon-bed` | surface | Small glyph backplates and platform labels. |
| Panel edge | `#434343` | `--color-panel-edge` | border | Visible equivalent of 20% white on graphite; a fine, restrained panel edge. |

### Page-type variants

| Only for | Name | Value | Token | Roles | Use |
| --- | --- | --- | --- | --- | --- |
| focused capability page cards | Soft detail | `#999999` | `--color-muted-card` | text | White at 60% on black, lifting toward #a1a1a1 on graphite. |
| focused capability pages | Soft lead | `#a6a6a6` | `--color-muted-explainer` | text | White at 65% on black for the intro, explanation and final supporting line. |

## Typography

- **Inter Display** — Title cards, supporting display copy, buttons and compact metadata. Tight optical display grotesk, with weight and close spacing doing the work rather than ornament. If unavailable, use **Inter**. Use its display optical size where supported; retain tight headline tracking. Font stack: "Inter Display", "Inter Display Placeholder", sans-serif.
- **Inter** — Card titles, FAQ questions and utilitarian footer text. Text grotesk with a tall x-height and open counters. Font stack: "Inter", "Inter Placeholder", sans-serif.

| Recipe | Font | Weight | Size | Line height | Tracking | Use |
| --- | --- | --- | --- | --- | --- | --- |
| display | Inter Display | 700 | 80px | 1 | -0.05em | White, centered opening promise. |
| heading-lg | Inter Display | 700 | 60px | 1 | -0.05em | Centered chapter, FAQ and conversion leads. |
| heading | Inter Display | 700 | 40px | 1 | -0.05em | Feature-panel headline; also a compact centered use-case lead on focused capability pages. |
| display-support | Inter Display | 600 | 30px | 1 | -0.02em | Large subordinate statements; default to visibly muted gray on black or graphite. |
| card-title | Inter | 700 | 24px | 1.4 | -0.04em, features "blwf", "cv03", "cv04", "cv09", "cv11" | Small-card headlines. |
| platform-line | Inter Display | 600 | 20px | 1 | -0.02em | Plain platform/category line with leading glyph before the landing headline. |
| question | Inter | 700 | 18px | 1.4 | -0.04em, features "blwf", "cv03", "cv04", "cv09", "cv11" | Accordion questions and footer product descriptor. |
| quote | Inter Display | 600 | 16px | 1.3 | -0.01em | Review text. |
| compact | Inter Display | 600 | 16px | 1.1 | -0.02em | Review attribution and compact comparison or process card copy. |
| primary-label | Inter Display | 600 | 16px | 1.4 | normal | Main action labels. |
| footer-heading | Inter Display | 700 | 16px | 1 | -0.05em | Footer group titles. |
| navigation | Inter Display | 500 | 14px | 1.2 | -0.02em | Nav and footer menu links, visually subordinate until needed. |
| proof-label | Inter Display | 600 | 14px | 1.6 | normal | Small usage claim beside the gold stars. |
| chapter-label | Inter Display | 600 | 14px | 1.4 | normal | Numbered chapter pill. |
| fine-print | Inter Display | 400 | 14px | 1.4 | -0.01em | Refund explanation and secondary footer description. |
| utility-label | Inter Display | 600 | 12px | 1.4 | normal | Compact download action in nav and footer. |
| release-label | Inter Display | 600 | 12px | 1.3 | -0.02em | Inline release metadata. |
| chip-label | Inter Display | 500 | 12px | 1.6 | normal | Compact feature tags and maker credit. |

### Page-type variants

| Only for | Recipe | Font | Weight | Size | Line height | Tracking | Use |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pricing sections | offer-support | Inter Display | 600 | 24px | 1.1 | -0.02em | Centered offer framing, with the follow-up punch line brighter. |
| focused capability page openings | focused-intro | Inter Display | 600 | 24px | 1.25 | -0.02em | Muted lead under the specific opening promise. |
| focused capability pages | focused-support | Inter Display | 600 | 20px | 1.3 | -0.02em | Muted explanatory and closing support. |
| focused capability page cards | focused-card-copy | Inter | 600 | 16px | 1.35 | -0.02em | Less compressed gray card paragraphs. |

**Notes:**

- Use compact leading for poster-like titles, not for every paragraph. Keep sentence case in headings and labels. The chapter rhythm gets its contrast from bold white over muted support, not from a second family or colorful headline fill.

## Layout

**Density:** Airy between sections and dense inside headline stacks, pills and cards.

### Spacing

**Spacing system:**

- **rhythm** 10px — A practical base for most gaps and insets, not a strict grid.

| Value | Use |
| --- | --- |
| 8px | Tight small-card title-to-copy gap. |
| 10px | Compact icon and proof groups. |
| 20px | Heading/support separation, grid gutters and FAQ rows. |
| 24px | Icon-to-copy and quotation header-to-body rhythm. |
| 30px | Standard card padding and closing action beats. |
| 40px | Outer rail insets and panel copy offsets. |
| 60px | Lead to demonstration, and between feature panels. |
| 80px | Lower inset under stacked feature captions and FAQ heading clearance. |
| 100px | Major chapter and footer breathing room. |

### Containers and grids

- **Page rail**: max width 1200px · side padding 40px. Centered outer rail with insets on interior sections; the opening demonstration may use the full rail.
- **Feature rail**: max width 1120px · gap 60px. Large product panels inside the primary rail.
- **Chapter copy**: max width 720px · gap 20px. Center typical chapter copy at this width; widen the opening headline column to 800px.
- **Card triptych**: max width 1120px · 3 columns · gap 20px. Three equal 360px tracks for comparison, workflow or testimonial stacks.
- **Question stack**: max width 600px · gap 20px. Centered on black; widen to 720px for longer capability questions.

## Corner radius

| Only for | Element | Radius |
| --- | --- | --- |
|  | Graphite panels | 30px |
|  | Main action and FAQ | 20px |
|  | Glass navigation | 18px |
|  | Icon backplate | 14px |
|  | Utility action | 8px |
|  | Status and chapter pills | 50px |
| pricing sections | Offer glass | 40px |
| focused capability demonstrations | Standalone video frame | 23px |

## Surfaces and depth

### Shadows

| Only for | Name | Value | Use |
| --- | --- | --- | --- |
|  | Toolbar inner light | `rgba(255, 255, 255, 0.2) 0px 0px 20px 0px inset, rgba(255, 255, 255, 0.2) 1px 1px 1px 0px inset, rgba(255, 255, 255, 0.1) -1px -1px 1px 0px inset` | Soft internal rim for floating nav glass. |
| pricing sections | Offer inner light | `rgba(255, 255, 255, 0.2) 0px 0px 40px 0px inset, rgba(255, 255, 255, 0.4) 1px 1px 1px 0px inset, rgba(255, 255, 255, 0.1) -1px -1px 1px 0px inset` | Deeper lit edge for the large glass purchase card. |

### Surfaces

#### Black stage · level 0

**Use:** Continuous canvas.

**CSS:** `background: #000000`

**Observed:** Text chapters read as islands on the same black, not alternating theme bands.

**Transfer:** Keep a continuous black bed even between unrelated content blocks.

#### Graphite shell · level 1

**Use:** Feature panels, testimonials, and compact cards.

**CSS:** `background: #141414; border-radius: 30px; overflow: clip`

**Observed:** The restrained hairline treatment is a separate 1px inset overlay using 20% white, not a thick frame. Large panels clip the demonstration to the silhouette.

**Transfer:** Use an inset pseudo-element for the hairline wherever an edge needs definition.

#### Atmosphere fade · level 1

**Use:** Dissolve between artwork and black.

**CSS:** `background-image: linear-gradient(rgba(0, 0, 0, 0) 0%, rgb(0, 0, 0) 100%)`

**Observed:** A long fade, not a hard junction with the page.

**Transfer:** Orient the fade to meet adjoining black and keep it below foreground content.

#### Standalone video shell · level 1

**Only for:** focused capability demonstrations

**Use:** Framed, full-width walkthrough media.

**CSS:** `background: #141414; border-radius: 23px; overflow: hidden`

**Observed:** Media fills the rounded silhouette without a copy gutter.

**Transfer:** Use this tighter frame for the walkthrough itself rather than the editorial feature panels.

## Components

### Glass navigation

**Use:** Persistent desktop product navigation.

**CSS:** `width: 704px; border-radius: 18px; padding: 10px 10px 10px 12px; backdrop-filter: blur(20px); box-shadow: rgba(255, 255, 255, 0.2) 0px 0px 20px 0px inset, rgba(255, 255, 255, 0.2) 1px 1px 1px 0px inset, rgba(255, 255, 255, 0.1) -1px -1px 1px 0px inset`

**Text style:** `navigation` — Inter Display 500 · 14px/1.2 · tracking -0.02em

**Observed:** Fixed near the top center, 20px down; small square app mark plus brand left, a run of subdued text links center, Utility action right. The material picks up light or UI behind it rather than becoming opaque.

**States:** Declared: hover on text links sets color to white; focus-visible styling not specified.

### Primary action

**Use:** Main purchase or download.

**CSS:** `background: #ffffff; color: #000000; padding: 15px 30px; border-radius: 20px; gap: 10px; display: flex; align-items: center; justify-content: center`

**Text style:** `primary-label` — Inter Display 600 · 16px/1.4

**Observed:** A small black platform glyph precedes the label; one dominant centered action, not an equal pair.

### Utility action

**Use:** Download beside navigation and in the footer product block.

**CSS:** `background: #ffffff; color: #000000; border-radius: 8px; padding: 8px 16px; gap: 6px`

**Text style:** `utility-label` — Inter Display 600 · 12px/1.4

**Observed:** Leading platform glyph, short nav label; fuller platform label in the footer.

### Release pill

**Use:** Small actionable release metadata before the landing promise.

**CSS:** `background: rgba(255, 255, 255, 0.1); border-radius: 50px; padding: 9px 16px 8px; gap: 6px`

**Text style:** `release-label` — Inter Display 600 · 12px/1.3 · tracking -0.02em

**Observed:** Dim descriptors, brighter version and recency values, then a restrained right arrow. Numbered chapter pills reuse the smoke silhouette with the chapter-label recipe and no arrow.

### Proof strip

**Use:** Compact quantified reassurance above the conversion action or offer card.

**CSS:** `display: flex; align-items: center; justify-content: center; gap: 10px`

**Text style:** `proof-label` — Inter Display 600 · 14px/1.6

**Observed:** Five small, close-set gold stars at left, a short white usage line at right. The number is part of the sentence, not a display numeral.

**Transfer:** Use a compact verified proof statement; only show rating symbols if supported.

### Feature tile

**Use:** Comparison options, short workflow steps and capability summaries.

**CSS:** `background: #141414; border-radius: 30px; padding: 30px; gap: 24px; display: flex; flex-direction: column`

**Text style:** `card-title` — Inter 700 · 24px/1.4 · tracking -0.04em

**Observed:** Top-left glyph on a 48px square Icon bed with 14px corners. Then optional step label, title and compact description. The preferred option can invert the icon bed; focused summaries use the muted card copy recipe.

### Quote card

**Use:** Standalone customer proof or a staggered three-column review deck.

**CSS:** `background: #141414; border-radius: 30px; padding: 30px; gap: 24px; display: flex; flex-direction: column`

**Text style:** `quote` — Inter Display 600 · 16px/1.3 · tracking -0.01em

**Observed:** Top row pairs a subdued name with right-aligned gold stars; quote below in brighter text. Cards in a column stack at their natural heights, not a uniform row of tall blocks.

### FAQ disclosure

**Use:** Collapsed objection-handling row.

**CSS:** `background: rgba(255, 255, 255, 0.05); border-radius: 20px; padding: 0 20px; min-height: 65px`

**Text style:** `question` — Inter 700 · 18px/1.4 · tracking -0.04em

**Observed:** Small muted plus at left before the question; answer belongs inside the same disclosure.

### Footer directory

**Use:** Product identity and grouped links before the art finale.

**CSS:** `display: flex; align-items: flex-start; overflow: hidden`

**Text style:** `footer-heading` — Inter Display 700 · 16px/1 · tracking -0.05em

**Observed:** Product block wider at far left with mark, descriptor, short line, Utility action and maker credit; three narrower link groups to the right, with a second group stacked below the menu. Headers are white, links subdued. Center the directory above the separate art field.

### Offer card

**Only for:** pricing sections

**Use:** Single purchase instrument instead of a plan grid.

**CSS:** `width: 400px; padding: 30px; border-radius: 40px; backdrop-filter: blur(40px); gap: 30px; box-shadow: rgba(255, 255, 255, 0.2) 0px 0px 40px 0px inset, rgba(255, 255, 255, 0.4) 1px 1px 1px 0px inset, rgba(255, 255, 255, 0.1) -1px -1px 1px 0px inset`

**Observed:** Centered app identity, three-way smoke selector with a white active segment, large white price beside a smaller struck-through price, inset offer box with a thin white progress line on a dim track, checked inclusions, then full-width Primary action.

**Transfer:** Keep the single illuminated instrument; omit discount or capacity language when it doesn't describe the actual offer.

## Imagery and graphics

### Split-spectrum ribbons

**Use:** Hero light and returning conversion backdrop.

**Observed:** Huge overlapping translucent folds, electric blue at left and burnt orange at right in the opening. A narrow, bright curving edge falls away into a soft colored shoulder and then black. The silhouette has asymmetric bends; there is no hard rectangular art boundary. Offer and climax reverse warm and cool sides.

**Transfer:** Build a restrained abstract lighting scene independent of product category; use gradients along distinct curves, not a uniform mesh behind every section.

**Build:** Center a roughly 1200px wide SVG behind the copy. Draw two broad asymmetric closed Bézier folds, one sweeping in from the upper left into a low central trough, the other descending from upper right. Use cobalt-to-transparent and ember-to-transparent fills that fade inward; add a narrow 1–2px cyan/orange edge and duplicate it with 10px and 35px blur for near and far glow. Use a black mask/fade at the perimeter and lower edge. Stack the folds above black and below the app mark and copy.

### Lit app tile

**Use:** Small hero object and recurring identity mark.

**Observed:** A 100px square dark enamel-like tile with simple bright glyph, rounded edges and two-color reflections; cooler at upper left, hotter at lower right. It stays small against the field.

**Transfer:** Use one original glyph representing the tool or result; a CSS tile is enough if the material and edges are convincing.

**Build:** Back the 100px dark rounded square with a 120px layer at 30px radius, blur 10px. Use a 320deg gradient: ember at 0%, oxide at about 11%, transparent at 50%, cobalt at 90%, cyan at 100%. Put the glyph on top of the dark tile; use a fine inner reflection on the rim rather than tinting the glyph.

### Product close-ups

**Use:** Walkthroughs, feature panels and closing payoff.

**Observed:** Dark desktop app chrome, very large readable fragments of real controls and a bright working canvas. Blue UI highlights, vivid previews and occasional sky, landscape or pixelated artwork occur inside the image. Side-by-side panels cut into the oversized image; stacked panels show more of the window, inset inside graphite.

**Transfer:** Demonstrate one action at a time. For a non-software product, use a close, legible photo of the operating detail or output on the same dark stage; do not fake a dense interface.

### Wordmark behind light terrain

**Use:** Shared final image after the link directory.

**Observed:** A huge dark-white word silhouette, spanning up to 1200px in a 223px-high SVG box, behind full-bleed art roughly 446px high. Multiple low, undulating dune ridges carry icy blue and hot orange edge light, with rust, navy and violet shaded slopes and fine terrain texture. Foreground ridges obscure the bottom of the letters; the image continues to the page edge.

**Transfer:** Fit the new wordmark to the width rather than forcing a fixed letter size. Keep a quiet horizon behind the letters and a luminous foreground in front.

**Build:** Use a 1440×446 SVG artboard with three to five filled Bézier ridge silhouettes layered back to front. Place the wordmark near the horizon at 10% white between the back haze and foreground shapes. Shade each slope toward near-black, with blue/cyan on some crests and ember/orange on others; duplicate 2px crest strokes with 8px and 24px blurs. Mask faint repeating fine contour strokes into the nearest slopes and fade the top of the whole scene into black.

### Icons

**Observed:** Small filled glyphs, principally 16px and 24px; dark on white actions, light on dark icon beds. Feature icons sit in 48px squares; gold stars form a different, compact proof register. FAQ plus signs are deliberately quiet.

**Transfer:** Choose one flat monochrome icon family and use distinct silhouettes for each operation. Keep color in proof and lighting, not in a rainbow of feature pictograms.

## Section recipes

How recurring sections are built.

### First screen: Product stage opening

**Observed:** Black stage, then Split-spectrum ribbons spanning most of the width and dissolving near the bottom of the title, then the Lit app tile and centered copy. Glass navigation floats above everything. At 1440px the tile starts after about 140px of top room; a 60px beat separates it from the Release pill. Follow with a platform line, the white two-line display across an 800px column, a muted three-line support, Proof strip and Primary action, with roughly 20px stack gaps. A last low-contrast line of tiny capability words fits above the 900px fold. The broad walkthrough starts at 882px, so the usable media view is below the fold; the object that reads in the opening is the tile.

**Transfer:** Default to this centered, badge-led landing composition. Without original media, combine the SVG ribbons and a single custom glyph tile, then stage a real result below. A focused capability page can instead start with a platform pill over the same spectral lighting, a specific three-line promise and a visible top slice of a rounded media frame.

**Avoid:** Do not make this a left-copy/right-mockup hero, a wall of UI in the first viewport, or an unbroken bright gradient behind all of the text.

**Text style:** `display` — Inter Display 700 · 80px/1 · tracking -0.05em

### Chapter title card

**Observed:** Center heading-lg and display-support on black, about 20px apart. When organizing a long feature story, add a numbered smoke pill with an ordinal, middle dot and short payoff. Give it room to read before the next visual, generally 60px away.

**Transfer:** Chapter labels mark changes in the user's desired outcome, not categories in the backend.

**Text style:** `heading-lg` — Inter Display 700 · 60px/1 · tracking -0.05em

### One detail at a time

**Observed:** Alternate 1120px Graphite shells: a 500px-high split with copy about 40px inside the edge and an enlarged shot clipped on the other side; then a stacked layout with broader inset media above left-aligned copy, about 80px clear below the copy. Use heading and display-support separated by 20px.

**Transfer:** Choose an image crop that makes the payoff obvious in each panel. Vary the image position without changing the panel material or type scale.

**Text style:** `heading` — Inter Display 700 · 40px/1 · tracking -0.05em

### Triptych and proof deck

**Observed:** The Card triptych gives each Feature tile equal width. Quote cards use the same spacing but stack at uneven heights; a single centered review on the question rail also works directly after a walkthrough.

**Transfer:** Use parallel choices or steps only when they can be scanned in parallel; keep reviews conversational and visually quieter than the product panels.

### Questions on black

**Observed:** A centered heading-lg sits about 80px above a tight column of FAQ disclosures. The brighter question text reads clearly over separate quiet rows, without a surrounding card.

**Transfer:** Keep the real objections close to the final action; add an intro only when the scope needs clarification.

### Spectral closing call

**Observed:** Heading-lg and display-support over black, then a Primary action, a small dot-separated reassurance line and a broad Product close-up below. Warm-left, cool-right ribbons grow behind the lower copy and action, partly hidden by the product. A compact endorsement block can sit between this and the footer.

**Transfer:** Echo the opening lighting with reversed color placement, and show the finished result rather than restarting the feature tour.

**Text style:** `heading-lg` — Inter Display 700 · 60px/1 · tracking -0.05em

### Directory into horizon

**Observed:** After roughly 100px of top breathing room, the Footer directory fills the interior rail. Far below the link heads, Wordmark behind light terrain turns the last roughly 450px into a full-bleed picture. The footer ends in the art on both page types, not in a legal bar below it.

**Transfer:** Keep functional items above the art and put a readable brand identity there as well; the big ghosted word is a silhouette, not navigation.

### Capability opening variant

**Only for:** focused capability pages

**Observed:** Start the centered stack about 160px down with a 32px-high dark platform label. A tall, narrow field of blue and orange folds sits behind a white three-line display. Follow with focused-intro and one Primary action. A dark, rounded media block about 1000px wide begins around 655px, so it is already visible in the first screen. No separate large app tile or star strip in this opening.

**Transfer:** Use a plain platform/context pill and show the beginning of the demonstration sooner when the visitor already knows the job they want done.

**Text style:** `display` — Inter Display 700 · 80px/1 · tracking -0.05em

### Lit purchase instrument

**Only for:** pricing sections

**Observed:** Centered heading-lg, offer-support, fine print and Proof strip lead into a single Offer card. Reversed Split-spectrum ribbons sit low behind it, so the cold and warm colors bloom through the lower glass rather than behind the top headline.

**Transfer:** Make one decision legible first, then place selection, cost, confidence and action in the same glass shell.

### Compact final call

**Only for:** focused capability pages

**Observed:** Graphite shell with about 100px vertical padding; centered heading-lg, focused-support and Primary action with 20px beats. No large scene in this call; the theater returns in the shared footer.

**Transfer:** Use this concise band to close a single-job page without adding a second full demonstration.

**Text style:** `heading-lg` — Inter Display 700 · 60px/1 · tracking -0.05em

## Page flow

**Storyline:** Promise → demonstration and capability chapters → human proof → objection handling → final action → directory and lit horizon.

### Flagship product landing: make a specialized tool feel approachable and worth getting now

1. **Promise** — Badge-led Product stage opening with one large white conversion action.
2. **Product proof** — Wide walkthrough and a single quote, then another headline-led visual presenting the alternative to the old workflow.
3. **Comparison and process** — Short card triptychs and a demonstration reduce the job to a few concrete moves.
4. **Capability chapters** — Numbered title cards and alternating clipped or stacked product panels, then the handoff or sharing payoff.
5. **Social proof and offer** — Staggered quotes, followed by the Lit purchase instrument.
6. **Objections and closing** — Questions on black, Spectral closing call with reassurance and a last product image, then a small endorsement.
7. **Identity finish** — Directory into horizon.

**Transfer:** Build around the strongest actual outcome and map chapters to the new product's jobs; compress the tour if fewer distinct demonstrations are needed.

### Focused capability landing: answer a specific use case and move directly into trying the product

1. **Specific promise** — Capability opening variant with media already entering the first screen.
2. **Capability breakdown** — Three icon tiles, a centered explanation, a wide walkthrough and one cropped feature panel.
3. **Fit and proof** — Compact use-case lead and a pair of quotes.
4. **Objections and action** — Specific question stack and Compact final call.
5. **Identity finish** — The same Directory into horizon.

**Transfer:** Zoom in on one intent, use muted explanatory recipes and replace the full commerce scene with a direct action.

## Writing

Practical, encouraging and commercially direct. Sell a better-looking or easier result by naming the small concrete actions that get the reader there.

**Do not copy:** Replace the original marks, app art, names, testimonials, prices, usage counts, offer limits and guarantees with the new product's own material and verified terms. The examples below show the pattern only; write new copy for the new product.

- **Addressing the reader:** Speak to 'you' and 'your'; name the product plainly when explaining what it handles for the reader.
- **Rhythm:** Short sentence fragments for punch, two balanced sentences for a contrast, and verb lists for the actual sequence. Sentence case; enthusiasm comes from pace, with a rare emoji in the offer.

| Role | Pattern | Typical length | Examples of the pattern |
| --- | --- | --- | --- |
| Hero headline | Verb and desirable finished result; capability-led variants state the exact task and platform. | About 7–12 words | “Create beautiful movies from your screen.”<br>“Screen Recorder with Audio and Camera App for macOS” |
| Chapter promise | Pair a payoff with a foil or put two short imperatives side by side. | One short line or two clipped sentences | “A finished demo in minutes, not days.”<br>“Capture every channel. Keep every take in sync.” |
| Feature heading | Name the mechanism, then use 'so' to cash it out in user terms. | About 8–14 words | “Smooth cursor motion, so viewers never lose track” |
| Supporting line | Sequence real actions with commas; finish with the outcome or reduced effort. | One or two sentences | “Record, pick a style, share. A polished product demo in minutes — no editing skills required.” |
| Primary action | Concrete transaction verb plus price or platform. | One short button label | “Get [Brand] – $39”<br>“Download for macOS” |
| FAQ question | First-person practical constraint, phrased as a real question. | One sentence | “Can I use a built-in or external camera?” |

**Words and phrasing to use:** pick a style; in sync; one click; so you can; the moment it’s done

**Avoid:** revolutionary ecosystem; unleash your potential; synergy; best-in-class without specifics

**Rules:**

- Pair each technical noun with a readable consequence.
- Use a middle dot for adjacent short labels and reassurance clauses, not for long prose.
- Put payment and platform terms in plain sight; quantify time or adoption only when supportable.

## Do's and Don'ts

### Do

- Keep the 80/60/40px white title ladder tight at one line-height unit.
- Give the fixed toolbar about 20px of clearance from the top edge.
- Use 20px gutters between the 360px card tracks.
- Leave 60px of black between feature stages so the crop reads as its own scene.
- Keep FAQ rows 65px high when collapsed and use a subdued leading plus.
- Put the giant footer word at 10% opacity behind the terrain, not over its brightest ridge.

### Don't

- Do not make every action a 50px-radius pill; save that shape for metadata.
- Do not replace the 18px-corner glass toolbar with a solid full-width black strip.
- Do not turn proof into a giant number grid; keep the 14px usage line next to small stars.
- Do not add broad external drop shadows to graphite shells against black.
- Do not make comparison or testimonial columns touch; retain the narrow black channels.
- Do not give ordinary gray support copy the same white and weight as the title.

## Motion and responsive

### Responsive

**Observed:**

- The desktop layout has declared width boundaries around 810px and 1200px.

**Transfer:**

- On narrow screens, fit the dark tile and centered copy first, crop the colored folds independently of text, and stack panel copy with a purpose-cropped product detail rather than miniaturizing the whole working window.

**Unknown:**

- Exact narrow-screen navigation, media crops and fluid type values.

## How to use this guide

1. Start from the Essentials and the first-screen recipe; where the guide offers variants, use the default named for a new marketing page.
2. Plan the page before building: map your content onto the section recipes and page flow, then check the plan against the Do's and Don'ts.
3. Build with the tokens and component specs; recreate signature graphics with their build recipes instead of generic decoration, and use the named font substitutes if a font is unavailable.
4. Render the page at desktop and mobile widths, compare it with the Essentials and the Don'ts, and fix the differences before you finish.
