---
name: "shopify-product-landing-pages"
description: "Build or update Noyré Shopify product pages in the Calm Crown style (DM Sans + Playfair Display, brand blue, working quantity selector with gifts, Christmas bar and note, how-to steps, at-a-glance, FAQ, Meet section). Delivers one code page plus one prompt, in a single run."
---

# Shopify product landing pages (Noyré)

Use when Gabriel asks to build, copy or update a product page on noyre.net (store handle `noyres`, store domain `uub3ex-55.myshopify.com`). The Calm Crown page (template `product.calm-crown.json`) is the reference design. This skill replaces the old click-by-click method: pages are now delivered as **one code page with Copy buttons plus one prompt** for browser Claude, so there are no repeated stops and edits.

Live theme: "Build Your Store Theme", `gid://shopify/OnlineStoreTheme/134951141489` (role MAIN). Confirm with `themes(roles: MAIN)` before starting.

## What Claude can and cannot do (learned Dec 2026)
- Claude can read the live theme with GraphQL (`theme.files`) and can read and edit products and discounts.
- Claude **cannot write to the live theme**. `themeFilesUpsert` on MAIN is blocked and `theme_publish` can overwrite live work. Never use the theme tools to publish.
- So the theme part is always delivered as files for Gabriel's browser Claude to paste. Browser Claude is told: no Shopify theme tools or API, do not publish.
- Image uploads: Gabriel uploads with the Shopify upload widget (`upload_file` tool). Staged-upload `curl` is blocked.
- Claude can test the live storefront from the sandbox once `noyre.net` is in the environment's allowed hosts. Add it with `update_environment` if blocked.

## Step 0: ask everything first (one message, before building)
Ask once, in one message. Do not start until you have the answers, so the build runs in one go.
1. Product, handle and price. Where is it sourced, and are the specs verified? **Do not build until the supplier and specs are confirmed.** The page may only state what the product page or supplier data shows.
2. **One picture per "How to use" step** (usually 3). Ask for these before starting.
3. Product images for the gallery. Flag any image with claims (hair growth, medical, results) and ask for a replacement.
4. Gifts: are there any? Which products? If none, build the gifts banner hidden.
5. Quantity options: 2 options (1 and 2) by default. Gabriel will say when a 3rd or 4th is needed and what goes in it.
6. Sale end date for the countdown bar (store time zone America/Chicago, -06:00). Real deadline only.
7. Discounts that exist (read them with GraphQL, never guess).
8. Star reviews: Gabriel pastes his own review code above the title. Leave an empty slot and never write it.

## The design (keep the formatting the same every time; only the product content changes)
**Fonts and colours**
- Body: DM Sans (400, 500, 700). Titles: Playfair Display 500, colour #1f2433, letter-spacing -.4px. Load both from Google Fonts in the intro block.
- Brand blue #6c7ba2. Darker #4b5778 (text) and #56658e (badges and any white-on-blue text, for contrast). Soft fills #eef0f7 and #f4f6fb. Lines #dfe3ef.
- Rounded corners: 16px for cards and images, 12px for option cards, pill (999px) for buttons and badges. Thin 1px lines.

**Gallery**: media size "medium", thumbnail slider, 7 desktop thumbnails. The default size was far too big. Check the ratio on desktop and mobile.

**Checkout button**: round pill, brand blue, uppercase, min height 52px, white text.

**Above the fold, in order** (blocks in the `main` section; the bar is its own section above it)
1. `cc-christmas-bar.liquid`: full-width blue gradient bar, uppercase "Christmas Sale" title, small subtitle ("Ends in N days · 50% off + free shipping"), clock boxes for hours, minutes, seconds. It hides itself after the end date. Only use real sale terms.
2. Star reviews: Gabriel's own code, empty slot above the title.
3. Title.
4. `cc-intro.liquid`: small subtitle plus 3 benefits with circle check marks (short, from the product description only). It also holds the page styling for the whole template, scoped with `body:has(.cc-pdp)` so nothing leaks to other products.
5. Price, then variant picker.
6. `cc-qty-selector.liquid`: the working quantity selector (see below). The theme's own Quantity selector block stays in the template but hidden (eye icon), never deleted.
7. `cc-free-gifts.liquid`: gifts banner. **If the product has no gifts, add the block but set `"disabled": true` in the template so it is hidden.** Gabriel unhides it later.
8. Buy buttons (the round checkout button).
9. `cc-christmas-note.liquid`: "🎄 Order today, arrives before Christmas" pill with the sale line under it. Fairly small. The pill hides after the last order date that still arrives in time (cutoff = Dec 16 11:59 pm for 6 to 8 day delivery). After Christmas, switch it to a date in numbers, for example "Order by [date], arrives by [date]". Only claim a delivery date the supplier's shipping time supports.
10. `cc-trust.liquid`, payment badges (visa, master, american_express, paypal, apple_pay), estimated shipping (6 to 8 days unless told otherwise).
11. Sticky add to cart and Reviews: hidden.

**Quantity selector rules** (`cc-qty-selector.liquid`)
- Two cards, labelled "1 Crown Massager" / "2 Crown Massagers" (swap the product name). Thin outline cards with a round radio dot. The selected card has a 2px blue outline and a soft blue fill. Pill badge on the 2-pack (for example "Buy one, gift one"). "Just for you" under option 1. "One for you + one to gift" under option 2.
- "FREE" row with gift chips (photo + name) inside each option, only if there are gifts. The text under each option differs.
- Prices come from Shopify: price and compare-at price, 2 x for the 2-pack. **Never show "Save N%" unless an active discount really takes that much off at checkout.** `cc_two_off` stays 0 by default and the pill then says "3 free gifts".
- Behaviour: sets `quantity` on the product form and, before add to cart, adds that option's gifts to the cart through `/cart/add.js` (property `_gift`), skipping gifts already in the cart. It fires `cc:qty` so the gifts banner can lock and unlock. It intercepts the click on the theme's add-to-cart button (the form `submit` event did not work).
- A 3rd or 4th option: Gabriel will say when and what to put in it. Add a card in the same style.
- Keep the existing quantity labels rule: no invented bundle discount, no changes to option prices.

**Gifts banner rules** (`cc-free-gifts.liquid`)
- Pill label "FREE GIFTS · ALL 3 WITH 2 CROWN MASSAGERS" (swap names). Three columns on desktop, stacked rows on mobile. Names and strikethrough prices come live from the gift products, so they always match Shopify. A gift with no real price gets no strikethrough.
- Locked gifts (not unlocked by the current option) show grey and faded with a small lock on the image corner. Unlocked gifts show in full colour. It listens for the `cc:qty` event.
- Never show a discount code. No code field.

**Gift discounts must actually apply** (check with a real cart before saying it works)
- One automatic BXGY discount for all the gifts at the same threshold (for example "Buy 2, get 3 free": customerGets quantity 3, 100% off, all three gift products). Separate BXGY discounts for the same threshold do not stack on one order.
- Set `combinesWith` to true for product, order and shipping discounts on the gift discounts and on any storewide percentage discount.
- Shopify applies only one product discount per cart line unless combining is set. Do not add a fixed "$X off 2" product discount next to the gift discount. It will not combine, so the page price would not match checkout.
- Do not create, edit or delete a discount without asking Gabriel first (he approved the changes made on Dec 1 and 2, 2026 only).
- Test the live cart (see Verification) for both options and report the real totals.

**Below the fold** (`cc-landing.liquid`, one Custom Liquid section after the main section)
1. **How to use**: "Three steps, start to finish." Numbered steps with a short title and one or two sentences each. **One picture per step**, from Gabriel, rounded 16px, same ratio for all. Preview the layout once, then keep it.
2. A picture-and-text section (image + a few plain sentences).
3. "Everything in <underlined phrase>": icon feature list.
4. "[Product] at a glance": a table of rows with circle check marks. The word "glance" has the small curved line under it (`.cc-ul`).
5. Returns note. Only real policy text.
6. **Questions**: the FAQ accordion in the same fonts, with "+" turning into "–". Gabriel removes the theme's old FAQ block, so do not leave a second FAQ.
7. **"Meet the [product]."**: closing section with one line of specs and a button that shows the price.
8. Icon strip (free shipping, delivery time, returns, secure checkout) and the footer, which already exists.

## Page content rules (all pages)
- Only facts the product page or supplier data supports. No health, hair-growth, medical or results claims. Do not copy hair-growth wording from other sellers' listings.
- No invented reviews, ratings, review counts, stock counts, reserved-cart timers, daily-loop countdowns, "Best Seller" or "only N left". Urgency only from a real deadline.
- Prices, titles, product status and inventory stay as they are. The sale line must match a real discount in Shopify.
- No codes shown on the page. Plain words and short sentences.

## Hard rules (always)
- Never edit the master template, the default `templates/product.json`, a template another product uses, or `sections/header-group.json`, `sections/footer-group.json`, `config/settings_data.json`. New code goes only in Custom Liquid blocks and new sections of this product's own template, scoped with a class prefix. No global CSS.
- Record the `checksumMd5` of those shared files (and `templates/product.compression-boots.json`) before starting. They must be unchanged at the end.
- If a shared section is touched in the editor and "Unsaved changes" shows, discard it with the editor's exit button, then "Leave page".
- Shopify AI (Sidekick): if it proposes changes to prices, titles, status, discounts, inventory or settings, undo them and report it.
- Do not publish or push to the live theme without Gabriel's explicit yes.

## One run: how to build a page
1. **Step 0** questions. Wait for the answers.
2. **Every product gets its own template** (`product.<slug>.json`), so it is editable in the Shopify theme editor and nothing else changes. This is always step one, never "if needed". Never build on the default `product.json`, the master, or a template another product uses. Create it: theme editor, template dropdown, Products, Create template, slug `<slug>`, based on the master, then Admin > Products > the product > Theme template > pick it > Save. Verify with GraphQL that the product's `templateSuffix` is unique.
3. Copy the files in `templates/` to a scratch folder. Replace every product-specific word: product name, specs, steps and their pictures, FAQ answers, at-a-glance rows, handles and variant IDs, gift handles, prices (prices stay live from Shopify), sale end date. Use only supported facts.
4. Build the template JSON from `templates/product.TEMPLATE-REFERENCE.json`: same block order, `media_size` "medium", old Quantity selector hidden, gifts block `disabled` if no gifts.
5. Preview with Playwright (strip Liquid, load the DM Sans and Playfair fonts), at desktop width and 390 px. Check the quantity selector (select 1, then 2) and the gift lock.
6. Make the code page: `python3 -I templates/build-code-page.py OUT.html "Title" "1|Block name|Where it goes|file" ...`. Publish it with the Artifact tool as one private page. Give Gabriel the link and the single prompt below.
7. After Gabriel saves in the editor, **verify on the live store** (below), including a real cart with both options.

**The one prompt for browser Claude** (adapt block names):
```
Do NOT use any Shopify theme tools or the API, and do NOT publish anything.
Open <artifact link>. It has numbered code blocks, each with a Copy code button.
In the Shopify theme editor (template <slug>), for each block: click Copy code, go back to the editor, add or open the named Custom liquid block, select all, paste, and put it where the list says.
Hide the old Quantity selector with its eye icon (do not delete). Click Save.
Then preview the page on desktop and mobile and tell me what you see: quantity options 1 and 2, locked and unlocked gifts, the checkout button, the note under it.
```
The product's own template must already exist (step 2 above) before the prompt is sent.

## Verification
Query only the files you need (explicit filenames):
```graphql
{ theme(id: "gid://shopify/OnlineStoreTheme/134951141489") { files(first: 30, filenames: ["templates/product.<slug>.json","config/settings_data.json","sections/header-group.json","sections/footer-group.json","templates/product.json","templates/product.compression-boots.json"]) { nodes { filename checksumMd5 updatedAt body { ... on OnlineStoreThemeFileBodyText { content } } } } } }
```
Strip the leading `/* ... */` comment, parse the JSON, and check that each Custom Liquid block's text equals the file you sent, the block order matches, and the old Quantity selector is hidden. Large results are saved to a file; read them with `python3 -I`.

Then run a phone-size live test with Playwright against `https://noyre.net/products/<handle>`: select each option, add to cart, read `/cart.js`, and report the items, gift prices ($0) and the total with the storewide discount. Say plainly if a live check was not possible.

Finally re-check the shared-file checksums and that prices, titles and status match.

## Final report (always)
What was built; the live cart totals for each option; any gift or discount issue found; every [CONFIRM] item (policy wording, shipping promise vs supplier ship time, unverified specs); images with claims; anything blocked. Remind Gabriel that a gift stays in the cart (and is charged at its normal price) if the customer removes the massager, unless a cart script is added.

## Legacy (older pages, Oct 2026)
The 24 pages built from the `compression-boots` (Leg Lounge) master used a click-by-click theme editor method and a "claim bubble" design ("Claim 10% OFF at checkout"). That method and its screen coordinates are retired. The bubble design is not part of the standard page. Do not use it unless Gabriel asks, and only while the automatic BEAUTY discount is active.
