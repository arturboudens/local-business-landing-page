---
name: local-business-landing-page
description: Build conversion-focused landing pages for real-world businesses (clinics, dental and aesthetic practices, shops, restaurants, gyms, salons, studios, law and accounting firms, contractors, schools). Use this skill whenever the user asks for a landing page, one-page site, "site de uma página", sales page, or page redesign for a business that serves customers in a physical place or a defined service area, even if they only say "make me a site for my clinic" or paste a brief. It enforces a strict anti-AI-slop design contract, a no-invented-evidence rule for testimonials and metrics, and the local trust and conversion blocks (real proof of the work, address, hours, click-to-call, map, professional registration) that these pages fail without. Also use it when auditing or fixing an existing landing page for these businesses.
---

# Local business landing pages

These pages fail for two reasons, in this order: they carry no credible proof that the business is real and good at what it does, and they look like every other AI-generated page, which is itself a trust signal in the wrong direction. A visitor deciding whether to let a dentist near their teeth or a contractor near their house is running a fraud check, not admiring your typography. Design for that.

Work in this order: intake, proof inventory, design plan, build, audit, delivery package. Do not skip to code.

## 1. Intake

Ask only for what you cannot infer, in one batch, and never invent an answer to move faster. Minimum set:

- Business, exact legal and trading name, city, and neighborhood.
- The single action the page must produce (booking, WhatsApp message, call, quote form, store visit, purchase). One primary action. Everything else is secondary.
- Who is deciding, what they fear, and what they compare against. "Anyone who needs a dentist" is not an audience.
- Assets they actually have: photos of the real place, real team, real work, logo files, existing reviews, price ranges, hours, address, phone, registration numbers.
- Regulated vertical? Health, legal, financial, food, childcare and education carry advertising rules that override design preferences.
- Jurisdiction: country, and state or province. Advertising rules, health-council rules, review and testimonial rules, privacy law, and accessibility law are all local, and they differ enough to change what the page may show. Brazil is the working default; if the business operates elsewhere or takes customers from abroad, establish that before building. See `references/local-business-playbook.md`.

If the user cannot answer the primary action question, the page cannot be designed. Push back before building.

## 2. Proof inventory, and the rule that governs everything

**Never fabricate evidence.** No invented testimonials, names, faces, star ratings, review counts, "500+ satisfied patients", awards, certifications, years in business, or client logos. This is not a style preference. It is fraud in most jurisdictions, it is the single fastest way to destroy a small business's credibility, and in regulated verticals it triggers professional sanctions.

The same rule applies to the demonstration of the work. A landing page that is all copy and no evidence of the actual product or service converts badly and looks like a template. For a local business the demonstration is: the real interior and exterior, the real team at work, the real equipment, the real dish, the real finished job, before and after where the vertical allows it, the real menu, the real waiting room.

When the assets do not exist yet, do not paper over the gap:

- Build the block at full fidelity with an obvious labeled placeholder that states exactly what asset goes there, at what aspect ratio and minimum resolution.
- Never substitute a stock photo of a different place or different people and present it as this business. If stock is used deliberately as illustration, it must be visually and contextually unmistakable as illustration, and credited where the vertical requires it.
- For testimonials, leave the block empty and structurally ready rather than filled with invented quotes.
- Output an asset request list in delivery (section 6) so the client knows exactly what to send.

Bad placeholder: a smiling stock family captioned "Our patients". Good placeholder: a flat block labeled "PHOTO: reception area, shot from the entrance, horizontal, min 2000px wide".

## 3. Design contract

Read `references/banned-patterns.md` before writing any markup. It carries the full list with the reason and the replacement for each item. The rules below are the compressed version and are not negotiable.

| Banned | Build instead |
|---|---|
| Gradient text, gradient in headings, harsh gradients, purple gradients | Solid ink colors; contrast and weight carry hierarchy |
| Purple and black palettes, neon, rainbow, basic pastels | A palette derived from the business's own materials, products, signage, or trade |
| Pure white page background | A tinted base (warm paper, ink-tinted gray, deep neutral); reserve pure white for a surface that must pop |
| Drop shadows, glassmorphism / liquid glass | Flat planes separated by hairline rules, background tint, and spacing |
| Soft corner radius | 0px by default, 2 to 4px if the brand justifies it, applied consistently |
| Lucide icons, emojis as icons, sparkle icons, checkmark bullets | Purpose-drawn SVG, or no icon at all; a bulleted list needs no ornament |
| Emojis anywhere in the interface | Words |
| Scroll-triggered animation, animated arrows, hover animation on everything | Static layout that is complete on paint; hover and focus states only where they mark something clickable |
| Bento grids, three feature cards in a row, dot grids, radial orbs, side accent borders on cards, terminal windows | Layouts that follow the real content; asymmetry, editorial columns, or a single wide unit if that is what the content is |
| Eyebrow tags above titles | Let the heading start the section |
| Inter, Geist, Space Grotesk | A deliberate pairing chosen for this business (see below) |
| Text-only logo as the brand mark | A real logotype or mark; if none exists, request it and set a temporary wordmark with intentional lettering, flagged as temporary |
| Three pricing tiers | The real commercial structure: a single price, a price range, per-service pricing, or "quote required" stated honestly |
| Em dashes in copy | Period, comma, colon, parentheses |
| "It's not X, it's Y" constructions | A sentence that states what the thing is |

Two clarifications, because a literal reading breaks the page:

- Banning hover animation everywhere does not mean removing interaction feedback. Clickable elements still need a visible hover state and a visible `:focus-visible` state. Use instant or near-instant state changes (color, underline, border) rather than transforms, scale, lift, or `transition: all`. Keyboard users must be able to see where they are.
- Banning scroll animation removes the fade-in-on-scroll pattern, not scroll-linked structure such as a sticky call bar.

**Typography.** Pick two faces with a reason you can state in one sentence, tied to the business: a display face carrying the character, a body face chosen for legibility at the sizes older customers will actually read. Local business audiences skew wider in age than SaaS audiences. Body text at 17 to 19px, line height 1.5 to 1.65, measure 60 to 75 characters. Self-host or use a font source the client can keep.

**Motion budget.** Roughly zero. If a page-load sequence or a single deliberate moment is genuinely right for the brief, it gets one instance, respects `prefers-reduced-motion`, and never gates content behind it.

## 4. Required page structure

Read `references/local-business-playbook.md` for the block-by-block detail, the regulated-vertical rules, and the copy patterns. The blocks a local business page cannot ship without:

1. Header with real mark, city or neighborhood, and the primary action as a persistent button.
2. Hero that names the service, the place, and the action in one screen, over real imagery of the business. No stock hero.
3. Proof of the work: real photography, before and after where allowed, portfolio, menu, results.
4. The offer stated concretely, with prices or honest ranges. "Consultation from R$X" beats silence; silence reads as expensive and evasive.
5. Who does the work: real names, faces, credentials, registration numbers.
6. Objection handling: parking, insurance and payment methods, waiting time, first-visit process, cancellation, accessibility.
7. Practical block: full address, embedded map, opening hours per weekday, phone as `tel:`, WhatsApp as `wa.me`, transit and parking notes.
8. Footer with legal identity (company name, tax ID, professional registration and technical director where required), privacy policy link, and terms where a transaction happens.

Any form that collects personal data needs a privacy policy link and a purpose statement next to the submit control. In Brazil this is an LGPD requirement, not a nicety. If no policy exists, generate a draft, mark it clearly as requiring the client's review, and never claim it was reviewed by counsel.

**Mobile is the page.** Most traffic to these businesses is a phone in a hand, often on a bad connection, often from a maps listing. Design the mobile layout first, put a call or WhatsApp control within thumb reach, and keep tap targets at 44px or larger.

## 5. Technical floor

- Favicon is mandatory: a real `.ico` or `.svg` plus an apple touch icon, referenced from `<head>`. A page without one looks abandoned in a tab strip.
- Reserve space for anything asynchronous. Every image and iframe (map, booking widget, review feed, social embed) gets explicit width and height or an `aspect-ratio` box, plus a neutral skeleton placeholder that occupies the final dimensions. Layout that jumps while loading loses the click.
- Real `<title>` and meta description with city and service. Open Graph image sized 1200x630.
- `LocalBusiness` (or the correct subtype such as `Dentist`, `Restaurant`, `Store`) JSON-LD with name, address, geo, phone, hours, and URL, matching the Google Business Profile character for character. Inconsistent name, address and phone data hurts local ranking.
- Semantic landmarks, alt text describing what the photo actually shows, contrast at 4.5:1 or better for body text.
- Ship images as compressed WebP with `loading="lazy"` below the fold and the hero image preloaded.

## 6. Verify before delivering

Run the audit script against the built files. It catches the mechanical violations, which is most of them:

```bash
python scripts/audit_landing_page.py <path-to-file-or-directory>
```

Errors must be zero. Warnings need a stated justification or a fix. The script does not judge whether the design is good, only whether it broke the contract, so still review the page yourself against sections 2 and 3.

## 7. Delivery

Hand over, in this order:

1. The page.
2. **Asset request list**: every placeholder, what it needs, dimensions, and why it matters. Group by "blocking launch" and "improves conversion".
3. **Claims to verify**: every number, credential, guarantee, and price on the page, for the client to confirm in writing before launch.
4. **Open decisions**: what you assumed and what the client should change.

State plainly which parts of the page are unfinished because assets or facts are missing. A page shipped with invented proof is worse than a page shipped with visible gaps.
