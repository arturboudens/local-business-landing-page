# Banned patterns

Every item is banned because it appears on AI-generated pages regardless of subject, because it damages conversion for a local business, or both. Each entry gives the reason and the replacement. The replacement matters more than the ban: removing a cliche and leaving a hole produces a worse page.

Contents:
1. Color and surface
2. Depth and material
3. Geometry
4. Layout
5. Icons and ornament
6. Typography
7. Motion
8. Copy
9. Structural omissions

---

## 1. Color and surface

**Gradient text and gradients in headings.** Banned. Gradient-filled type is the single strongest AI tell currently in circulation, it reduces legibility, it breaks at small sizes, and it does not survive a screenshot sent over WhatsApp, which is how these pages actually get shared. Use one solid ink color. Build hierarchy with size, weight, and space.

**Purple gradients, and purple-and-black palettes.** Banned. Violet-to-indigo on near-black is the default output palette and communicates "generic tech" to an audience looking for a dentist or a bakery. Derive the palette from the business itself: the tiles in the shop, the produce, the uniform, the signage that is already on the street, the material the trade works in. A visitor who has walked past the storefront should recognize the page as the same business.

**Harsh gradients generally.** Banned. Two saturated hues meeting at high contrast reads as a stock background. If a gradient is genuinely required (a photo scrim for text legibility), it must be a single hue moving in opacity only, and it must be doing a job.

**Neon.** Banned. High-chroma acid greens, cyans, and magentas fail contrast requirements at body sizes and misrepresent almost every real-world business. Exception: a business whose physical identity is genuinely neon, such as a bar with a neon sign, in which case the color comes from a photograph of that sign, sampled.

**Basic pastels.** Banned. The lavender, mint, peach, baby blue set reads as unserious for anyone spending real money or making a health decision. If the brief calls for softness, get it from a desaturated, slightly warm or slightly cool neutral with one committed accent, not from a full pastel palette.

**Rainbow coloring.** Banned. More than roughly four hue families on one page destroys the meaning of the accent color. Use one accent for the primary action, one supporting hue at most, and neutrals for everything else. The accent should appear rarely enough that it always means "click this".

**Pure white page background.** Banned as the base surface. `#ffffff` at full-page scale is glare on a phone and flattens every element onto the same plane. Use a tinted base: warm paper, ink-tinted gray, deep neutral. Reserve pure white for a small number of raised surfaces that should read as brighter than the page, if any.

## 2. Depth and material

**Drop shadows.** Banned, including `filter: drop-shadow()`. Soft shadows on cards are the default separation device and they smear on low-quality displays. Separate elements with hairline rules, a change in background tint, or space. Space is the strongest and the least used.

**Liquid glass and glassmorphism.** Banned. `backdrop-filter: blur()` panels are decorative, expensive to render on the mid-range Android phones this audience uses, and hurt text contrast. Use an opaque surface.

**Side tab borders on cards.** Banned. The 3 to 4px colored strip on the left edge of a card is a Bootstrap-era alert pattern used as decoration. If a card needs emphasis, change its background or its type treatment.

## 3. Geometry

**Soft corner radius.** Banned. The uniform 12 to 24px rounding applied to every card, button, image, and input is the visual signature of a template. Default to 0px. Up to 4px is acceptable if the brand has a reason, applied consistently across every element. Circles are permitted only where the content is genuinely circular, such as a round logo mark.

## 4. Layout

**Bento grids.** Banned. The mosaic of unequal tiles is a display technique for feature-rich software, and it forces real content into boxes that do not fit it. Let the content dictate: a gallery is a gallery, a price list is a list, a location is a map with an address beside it.

**Three feature cards in a row.** Banned as a default. Businesses rarely have exactly three equally important things, and the pattern signals that the content was invented to fill the shape. Show the actual number of services. If there are seven, show seven, in a list. If there is one thing that matters, give it the full width. Vary the weight so the most valuable service is visibly the most valuable.

**Dot grids and radial orbs.** Banned. Both are background filler that says nothing about the business. Blurred colored circles behind a hero are the most common AI background in existence. If the background must be more than a flat tint, use a photograph of the actual place or a texture drawn from the trade.

**Terminal windows.** Banned. Irrelevant to a clinic or a shop and a giveaway that a software template was repurposed.

**Eyebrow tags above titles.** Banned. The small pill reading "OUR SERVICES" or "WHY CHOOSE US" above every heading adds a word count and no information. Start with the heading. If the label carries real information, such as a date or a category, put it inline where it belongs.

**Three pricing tiers.** Banned as a default shape. Local businesses do not have Basic, Pro, Enterprise. They have a consultation price, a per-procedure price, a menu, a day rate, or a quote. Publish the real structure. Where the price genuinely varies, publish a range and the factors that move it, which converts better than hiding the number and is required practice in some regulated verticals.

## 5. Icons and ornament

**Lucide icons.** Banned. The library is the default in AI-generated interfaces and its uniform stroke set makes every page look identical. Draw the few icons the page needs as SVG, tied to the business, or use a licensed set the client already owns. Most local business pages need fewer than five icons, and several need zero.

**Emojis anywhere in the interface, and emojis used as icons.** Banned. Emojis render differently on every platform, break the type, and read as unprofessional for anyone deciding on a medical or legal service.

**Sparkle icons.** Banned. Sparkles mean "AI generated" to a growing share of the public and mean nothing to a bakery.

**Checkmark bullets.** Banned. Green ticks in front of list items are decoration that adds visual noise and implies verification the page has not earned. Use a plain list, or no marker at all with clear spacing.

**Animated arrows.** Banned. Bouncing scroll-down arrows tell the visitor to do what they already know how to do and pull attention away from the primary action.

## 6. Typography

**Inter, Geist, Space Grotesk.** Banned. All three are the current defaults and carry a strong sans-serif "startup" register that fits almost no local business. Choose a pairing for the specific business and be able to justify it in a sentence. Verify licensing for commercial use, verify Latin Extended coverage if the copy is in Portuguese (accented characters, cedilla), and check the numerals, since these pages are full of prices, hours, and phone numbers.

## 7. Motion

**Scroll-triggered animation.** Banned. Fade-and-rise on scroll delays content, fights fast scrolling, breaks on many mobile browsers, and is the most common signature of a generated page. The page should be complete the moment it paints.

**Hover animation on everything.** Banned as a blanket treatment, not as a concept. Hover exists to mark what is clickable. Apply an instant, unambiguous state change (color, underline, border weight) to interactive elements only. Do not animate transforms, lift, scale, or `transition: all`. Never remove focus indicators: `:focus-visible` must be at least as visible as hover. On touch devices hover does not exist, so nothing may depend on it.

## 8. Copy

**Em dashes.** Banned. The em dash in body copy is a reliable AI tell in both English and Portuguese. Restructure the sentence, or use a period, comma, colon, or parentheses.

**"It's not X, it's Y" constructions,** and the Portuguese equivalent "nao e X, e Y". Banned. The pattern claims a distinction without providing evidence and it is instantly recognizable. State what the thing is.

**Volume without demonstration.** Banned. Long paragraphs of adjectives with no photograph of the actual work is the failure mode of these pages. Every claim should sit next to the evidence for it: the price next to what it includes, the expertise next to the credential, the quality next to the photo of the finished job.

Additional copy rules for this page type live in `local-business-playbook.md`.

## 9. Structural omissions

These are banned absences. The page is incomplete without them.

**Missing favicon.** A missing favicon leaves a blank or default glyph in the tab and in the phone home screen shortcut, which reads as unfinished. Ship an `.svg` or `.ico` plus an apple touch icon.

**No demonstration of the real product or service.** Covered above and in the SKILL.md proof rule. A page with no evidence of the actual business is not a landing page, it is a brochure for a business that might not exist.

**Text-only logo standing in for a brand mark.** A wordmark set in the body font is the default when no logo was provided. If the client has a mark, use the vector file. If not, either request it or design an intentional wordmark with real lettering decisions, and label it as temporary in the delivery notes.

**No skeleton or reserved space for asynchronous content.** Maps, booking widgets, review feeds, and social embeds load late. Without reserved dimensions the layout jumps and the visitor taps the wrong thing or leaves. Give every async block a fixed `aspect-ratio` or explicit dimensions and a neutral placeholder that occupies exactly the final space. The placeholder should be a calm block, not a shimmering animation, which would violate the motion rules.
