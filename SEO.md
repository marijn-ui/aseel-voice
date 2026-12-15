# Changing the website without hurting search

Rules for anyone who changes aseelapp.com or aidos.com: Product, Marketing, Design and the AI team.
They cover SEO (Google and other search engines) and AEO (being the answer in AI search such as Google AI Overviews, ChatGPT and Perplexity).
SEO never beats the voice: keywords go into true, plain sentences that follow VOICE.md.
Owner: Marketing (CMO). Changes to these rules by pull request, logged in DECISIONS.md.

## The short version

1. Before you change anything, find its zone below: green, amber or red.
2. Green: change it. Amber: change it, then revalidate within 48 hours. Red: get Marketing's yes and a plan first, then revalidate.
3. URLs never change without a 301 redirect live the same day.
4. One page, one main keyword. Don't remove it from the title, H1 or first paragraph.
5. If you are not sure which zone a change is in, treat it as red and ask.

---

## The three zones

### Green: change freely

Low risk: these don't touch URLs, titles, templates or indexing. Follow the notes and no revalidation is needed.

| Change | Notes |
|---|---|
| Body copy on a page | Keep the main keyword in the H1 and early in the page, written naturally. Follow VOICE.md. |
| Prices, stock, product variants | Keep the product schema in step (it updates from the same data). |
| New products in an existing category | Use the slug rules below. Plain-text description, maker named. |
| New stories | Slug rules, one H1, author and date, alt text on every image. |
| Campaign progress, totals, dates | Numbers follow the voice rules: true today, with a source. |
| Swapping an image for another | Same size, alt text, width and height, WebP. |
| Colors, spacing and styling | As long as the layout doesn't move after the page loads, and text stays text (not baked into images). |
| Fixing typos and broken links | Always welcome. |

### Amber: change, then revalidate

These can raise or drop rankings. Make the change, then run the revalidation checklist (below) within 48 hours, and again at 2 and 6 weeks for titles and templates.

| Change | Why it matters | Rule |
|---|---|---|
| Title tag, H1 or meta description of a page | They shape what the page ranks for and how many people click | Change only for a clear reason. Keep the main keyword. Log before and after, then wait until Google has recrawled the page and you have a few weeks of data before changing it again, so the effect can be measured. |
| A page template or shared component (product, category, story, campaign, header, footer) | One change touches thousands of pages at once | Test on 5 live pages of that type before merging |
| Navigation and footer links | Internal links help search engines find pages and see which ones matter | Don't drop a link to a page that gets traffic without a reason |
| Category intro text and filters | Filters can create thousands of near-duplicate URLs | Filter and sort URLs (?color=, ?sort=) get a canonical to the clean category URL. Use a canonical or a noindex on a filter URL, not both |
| FAQ blocks | Readers and AI answers use them | Answer-first (see AEO rules). Only questions people really ask |
| Structured data (Product, ItemList, BlogPosting, Organization, BreadcrumbList) | It makes pages eligible for rich results such as product prices and stock | Validate after every change |
| Fonts | They affect speed and layout shift | Follow the font rules below |
| Images on templates (hero, category grid) | They are usually the slowest thing on the page | Follow the image rules below |
| Adding a script, tag, pixel, chat widget or app | Scripts slow pages down and can hide content | Load after the page. Remove the ones we stop using |
| A new page | It can steal rankings from an existing page | Check the sitemap and the keyword map first (see "When to create a page") |

### Red: Marketing's yes and a plan first

These can wipe out rankings overnight. Don't change them without Marketing's yes, a written plan (old to new), and the Product team doing the work. Revalidate the same day, then at 2 and 6 weeks.

| Change | Rule |
|---|---|
| A URL or slug of any live page | Only to fix a slug that breaks the rules, merge pages, or for a permanent rename. 301 from the old URL the same day. |
| Deleting, merging or splitting pages, categories or collections | Redirect map first: every old URL and where it goes. |
| Redirects | 301 for permanent, 302 only for a few days. Never chain (A to B to C): point A straight to C. Redirect only to a close replacement: Google treats redirects to the homepage or an unrelated page as a soft 404. |
| Canonical tags | Every page points to itself unless it is a true duplicate. |
| noindex, robots.txt, sitemaps | A wrong noindex drops pages from Google. A wrong robots.txt line can stop Google crawling the whole site. |
| The homepage | People and crawlers get the same page. No script that sends visitors somewhere else. |
| The title template (for example the "\| Aseel" suffix) | Added once, by the template, never also by hand. Tested on 5 pages of each type. |
| Rendering (moving pages from server to browser rendering, changing framework) | Titles, H1s, text, links and schema must stay in the HTML before JavaScript runs. |
| Domain, subdomain or language versions (hreflang) | Full redirect map and hreflang plan first. |
| AI crawler access in robots.txt | Keep OAI-SearchBot (ChatGPT search) and PerplexityBot allowed: they decide whether we can appear in those answers. GPTBot only collects data to train OpenAI's models, so allowing or blocking it is a business decision, not an SEO one. ChatGPT-User fetches a page when a user asks and may not follow robots.txt. |
| The "Search generative AI" setting in Google Search Console | Keep it on "Include". "Exclude" removes us from AI Overviews and AI Mode. |
| The main keyword of a page | Changing it is a DECISIONS.md row. |

---

## Rules by area

### Titles and descriptions

- Title: main keyword near the start, then "| Aseel" once. Google has no length limit but cuts long titles to fit the screen, so keep the important words in roughly the first 50 to 60 characters. Sentence case and no dashes (VOICE.md).
- Every page has its own title and H1. No two pages share them, including the homepage and section pages.
- No years in titles of pages we keep updating (guides, collections, appeals). Write "updated" in the page instead.
- Meta description: plain text, no HTML. Google does not use it for ranking and may show other text from the page instead, but a good one wins clicks. Aim for about 150 characters so it isn't cut off. Say what the reader gets and show proof (Omid ID, named maker, 48 hours).
- When text comes from a product or CMS field, strip HTML before it goes into a title or meta tag.

### Headings and content

- One clear main heading (H1) per page, with the main keyword, written for a person. Google can handle more than one H1, but one clear main heading helps it pick the right title for the result.
- Categories and collections get a short intro under the H1 (a few sentences): what it is, who makes it, how it ships.
- Every image has alt text that describes it. Decorative images get empty alt (alt="").
- Internal link text says what the destination page is about, usually close to its main keyword, and varies naturally. Never "click here".

### URLs

- Lowercase, words joined by hyphens: /shop-category/afghan-mens-coats
- No IDs or random numbers, spaces, capitals or symbols: not /hazaragi-dress-395, /Little Noor Afghani Dress, /SAM or /%245Challenge. Numbers that mean something are fine (/gifts-under-50). Capitals matter because URLs are case-sensitive: /Gifts and /gifts are two different URLs.
- No years in pages we keep: /qurbani, not /qurbani-2026.
- Short and descriptive. There's no required word count, but shorter slugs are easier to read and share.
- When a year is fine: one-off reports that will never be updated.

### Duplicates and new pages

- One topic, one page. Before creating a page, search the sitemap for one that already covers it.
- **When to create a page:** the keyword has a different intent from every existing page (buying vs learning vs giving), search demand we can see in Ahrefs, and we have real products, proof or a tool for it.
- **When not to:** spelling variants, singular vs plural, a color or size, price bands with nothing unique, or a category with only a handful of products. Those are filters (noindex) on the parent page.
- If two pages already show the same products or answer the same question, pick one. The other gets a canonical to it, or a 301 if it has nothing unique.

### Indexing

- noindex: cart, checkout, account, sign-in, search results, thank-you pages, thin filter and price-band pages.
- Never noindex products, real categories, collections, stories, campaigns or Grand Challenges.
- Every indexable page is in the sitemap. Removed pages leave the sitemap the same day.

### When things end

- **Product sold out for a while:** keep the page, mark it out of stock (page and schema), link to similar pieces.
- **Product gone for good:** 301 only to a close replacement (the same product's new version, or a very similar piece). With no close replacement, return 404 or 410. Google treats a redirect to the homepage or an unrelated page as a soft 404 anyway.
- **Campaign or Grand Challenge ends:** keep the URL. Show the result with proof and link to the current appeal. Never redirect to the homepage.

### Structured data

- Products: name, image, description, brand, offers, availability, shipping, returns. Reviews only from real reviews.
- Stories: BlogPosting (Article) with author and date. Every page: BreadcrumbList.
- Categories: ItemList is allowed but brings no rich result in Google for shop categories. Don't spend time on it.
- Organization (with social profiles) on the homepage and About page. Every page uses the same facts: name, what we do, where we work.
- Markup always matches what the reader can see.
- Don't add FAQPage markup. Google stopped showing FAQ rich results on 7 May 2026. Existing markup can stay if it matches the page, but it is not worth new work.

### Images

- WebP by default. AVIF with a WebP fallback for large photos. PNG only for logos and graphics with transparency. Never PNG for photos.
- Every image has width and height, so the page doesn't jump.
- Lazy-load only below the fold. The hero and the first row of products load straight away, and the hero gets fetchpriority="high".
- Size images to how they display. No 3000px photo in a 400px box.

### Fonts

| Format | Use it? | Why |
|---|---|---|
| WOFF2 | Yes, always | Brotli compressed, about 30% smaller than WOFF. Every modern browser supports it. |
| WOFF | Only when needed (see below) | Bigger. Most sites no longer need it. |
| TTF / OTF | No | Desktop formats, uncompressed. |
| EOT, SVG fonts | No | Obsolete. |

- Self-host fonts and keep the number of font files low: each family, weight and style is another download. font-display: swap. Fallback metrics set (next/font does this).
- **When to use a variable font:** three or more weights of one family. One variable WOFF2 replaces them all.
- **When to keep italic files:** only if pages actually use italic text.
- **When to add a WOFF fallback:** only if analytics show real visitors on legacy browsers (Internet Explorer 11 or old Android webviews, such as in-app browsers on older phones). Add it right after WOFF2, so modern browsers still download only the WOFF2. Check every 6 months and remove it when that traffic is gone.

```css
src: url("/fonts/brand-var.woff2") format("woff2"),
     url("/fonts/brand.woff") format("woff");
```

- **When to preload:** only the one or two font files used above the fold.
- **When to load Arabic-script fonts:** only on Dari or Pashto pages, with unicode-range.
- **When a system font is enough:** admin screens, the help center, internal tools.

### Speed

Targets (Google Core Web Vitals, measured on real visits at the 75th percentile, as in the Search Console Core Web Vitals report): LCP under 2.5 seconds, INP under 200 ms, CLS under 0.1.

- Third-party scripts load after the page. Every script has an owner and a reason.
- Put text, links and structured data in the HTML the server sends. Google can render JavaScript, but rendering can be delayed, and many AI crawlers don't run JavaScript at all.

### International

- **When to make a country or language page:** only when the content really differs (products, prices, currency, delivery or language) and there is search demand. A country name swapped into the same text is a duplicate.
- **When to add hreflang:** once a page exists in more than one language. Each version lists all versions, including itself. Add an x-default only for a fallback page (for example a language picker); it is optional.

---

## AEO rules: being the answer in AI search

AEO here means showing up in Google AI Overviews and AI Mode, ChatGPT, Perplexity and similar tools.

**What Google says (Search Central, 2026):** optimizing for generative AI search is still SEO. These features run on Google's normal ranking systems. Google does not use llms.txt, there is no special markup for AI, and content does not need to be split into chunks. What helps is original content with first-hand proof, accurate facts, clear headings, and pages that can be crawled and indexed.

**Our advantage:** Google's guidance asks for original, non-commodity content with a first-hand point of view, not summaries of what others said. Aseel has proof no competitor has: Omid ID verification, delivery photos, named makers, delivery within 48 hours. Put it on the page as text, not only in images.

Rules for guides, stories, FAQ blocks, category intros and the About page (not needed on checkout, account or donation forms):

- Write each question people ask as an H2 or H3, in their words ("How do I start a fundraiser?").
- Lead with the answer: the first one or two sentences under the heading answer the question on their own. Details come after.
- Steps as a numbered list.
- Numbers with their source and date, as VOICE.md already asks.
- Keep facts current. When something changes (fees, delivery times, a crisis), update the page and its "Updated" date.
- Facts about Aseel are the same everywhere (About page, Organization schema, product pages). Change them in one place first.
- Don't block AI search crawlers, and keep the Search Console "Search generative AI" setting on "Include".
- Products: keep Product schema complete, and keep products in Google Merchant Center, which Google's guidance for AI features recommends for product sites.

### Query fan-out

When someone asks Google AI Mode, AI Overviews or ChatGPT a detailed question, the AI splits it into several smaller searches, runs them at the same time and combines the answers. Google calls this query fan-out. Example: "how can I help families in Gaza" may become "is it safe to donate to Gaza", "which charities deliver aid inside Gaza", "how do I know my donation arrived" and "what does a food package cost".

How we use it:

1. For each main page, list the follow-up questions people ask. Sources: Ahrefs (Keywords Explorer, Questions and Also rank for), Google's "People also ask", and the questions in AI Mode answers for the main keyword.
2. Answer those questions on the main page, or on the supporting pages in its topic cluster, each with a clear heading.
3. Don't make a separate page for every variation of a question. Google treats that as scaled content abuse (spam). One strong page per intent.

### Topic clusters

A topic cluster is one main page (the pillar) on a broad topic, plus supporting pages that each answer one narrower question. The supporting pages link to the pillar, and the pillar links to each of them. Google says internal links help it find pages and understand how they relate, and readers can move through the whole topic.

Rules:

- Each cluster has one pillar. Each page in it has its own main keyword (see the keyword reference).
- Every supporting page links to the pillar with descriptive link text. The pillar links to every supporting page.
- Supporting pages link to each other only when it helps the reader.
- Shop clusters end in a product page. Giving clusters end in a donation or "Start your campaign" page.
- Before adding a page to a cluster, check it doesn't repeat the intent of a page already in it.

Our clusters today (all pages live on 15 Dec 2026):

| Cluster | Pillar | Supporting pages |
|---|---|---|
| Afghan saffron | /saffron | /stories/top-10-saffron-benefits, /stories/top-saffron-recipes, /stories/real-vs-fake-saffron-grades, /stories/afghan-vs-iranian-saffron, /stories/buy-real-afghan-saffron-abroad |
| Lapis lazuli | /collections/lapis-gemstone-jewelry | The lapis rings, bracelets, necklaces, pendants and earrings categories, /stories/lapis-lazuli-afghan-stone-jewelry-meaning-history |
| Afghan clothing | /stories/afghan-clothing | /stories/afghan-kuchi-dress, /stories/hazaragi-dress, /stories/afghan-chapan, /stories/afghan-pakol, /stories/afghan-men-clothes-perahan-tunban, and the matching shop categories |
| Afghan rugs | /collections/afghan-rugs | /stories/afghan-rugs and the rug categories people search for |
| Start a fundraiser | /stories/getting-started-with-aseel-campaign-an-easy-guide | /stories/fundraising-ideas (new), /stories/what-is-crowdfunding (new), /stories/best-crowdfunding-platforms-transparent-humanitarian-aid, /stories/best-gofundme-alternative, /stories/online-fundraising-platforms. All lead to /start-a-campaign |
| Fundraising for nonprofits (AidOS) | /stories/fundraising-platform-for-nonprofits | /stories/affordable-fundraising-platform-alternatives-nonprofits, /stories/online-donation-solutions-nonprofits-ngos, /stories/humanitarian-aid-management-software, /stories/digital-beneficiary-verification |

### Measuring AI visibility

Monthly, in two places:

- Google Search Console, Generative AI performance report: impressions in AI Overviews and AI Mode, by page and country.
- Ahrefs Brand Radar: where Aseel is mentioned in AI answers (Google AI Overviews, AI Mode, ChatGPT, Perplexity), which pages are cited, and which questions competitors answer and we don't. Baseline on 15 Dec 2026: 344 AI Overview answers, 83 ChatGPT, 77 AI Mode, 34 Perplexity.

---

## Launching a new page

For any new page we want found in search: a country launch such as Palestine, a campaign or Grand Challenge, a new category, a new guide. Adding a new page is an amber change. Merging or replacing old pages is red.

**1. Before writing**

- Keyword research in Ahrefs: one main keyword, supporting keywords, the questions people ask, global and country volumes, and keyword difficulty.
- Check what we already have. Search the sitemap and the keyword reference for pages on the same topic. If one exists, decide: update it, or create the new page and give each page a different main keyword. Never two pages for one intent.
- List the follow-up questions (query fan-out) the page will answer.
- Decide which topic cluster it joins and which pages will link to it.
- Pick the URL once, following the URL rules. It never changes after launch.

**2. Writing**

- Title, H1 and meta description per the rules above, with the main keyword.
- Lead with the answer. One question per heading.
- First-hand proof as text: what we deliver, where, how it's verified, with numbers, sources and dates.
- Internal links out to the pillar and related pages, and links in from the hub and the most closely related live pages.
- Images: WebP, width and height, alt text, real photos for real people and places (AI-DISCLOSURE.md).
- Run the voice check before publishing.

**3. Technical, before going live**

- The page renders its text on the server, has a canonical to itself, no noindex, and is in the sitemap.
- Structured data that fits the page type (BreadcrumbList on every page; Product or BlogPosting where they apply), passing the Rich Results Test.
- PageSpeed Insights on mobile shows no new problems. (The Core Web Vitals targets are judged on real-visit data in Search Console, which builds up after launch.)

**4. Launch day and after**

- Request indexing in Search Console.
- Run the revalidation checklist at 48 hours, 2 weeks and 6 weeks.
- At 6 weeks, check the Search Console Generative AI report and Brand Radar for the page.

**When the topic is in the news (a crisis, a conflict, an emergency appeal):**

- Target the lasting intent (for example "donate to Palestine", "aid for families in Gaza") on a stable URL, not a dated headline. Update the same page as things change, with a visible "Updated" date.
- Every fact has a source and a date. Nothing unverified, and no fake urgency (VOICE.md).
- Google holds topics that affect people's money, health or safety to a higher standard of trust ("Your Money or Your Life" in its quality guidelines). Donations count. Show who we are and how aid is verified, more clearly here than anywhere.
- One main page per topic. News updates go in stories that link to it, each with its own main keyword.

---

## Revalidation checklist

Run this after every amber or red change. Note the result in the pull request.

**Before the change (red changes, and amber changes to templates or titles):**

1. Note the page's keywords, positions and traffic in Ahrefs (Site Explorer, Organic keywords).

**Within 48 hours after:**

1. Open the changed page, and 5 pages of the same type if it was a template.
2. View the page source (not the rendered page) and check: one title with "| Aseel" once, one H1, plain-text meta description, canonical pointing to the right URL, no stray noindex.
3. Old URLs (if any changed) return a 301 to the new URL in one hop.
4. Structured data passes Google's Rich Results Test (or the Schema Markup Validator for types Google has no rich result for).
5. The sitemap lists the new URLs and not the old ones.
6. PageSpeed Insights on mobile shows no new problems, and the Search Console Core Web Vitals report doesn't get worse in the following weeks.
7. Google Search Console: inspect the URL and request indexing.
8. For site-wide changes: run an Ahrefs Site Audit crawl and compare errors with the last crawl.

**At 2 and 6 weeks after (red changes, titles and templates):**

1. Compare keywords and traffic with the "before" numbers in Ahrefs.
2. If a page dropped for its main keyword and is still down at both checks (rankings move day to day, so look for a lasting drop), flag it to Marketing and decide: fix or roll back.
3. Log the result in DECISIONS.md.

---

## Pull request checklist

Copy into any pull request that changes the website.

```
SEO zone of this change: green / amber / red
- [ ] Main keyword still in the title, H1 and opening paragraph
- [ ] No URL changed, or each changed URL has a 301 (one hop)
- [ ] One clear H1, title with "| Aseel" once, plain-text meta description
- [ ] Canonical, noindex and sitemap correct
- [ ] Images: WebP, width and height, alt text, hero not lazy-loaded
- [ ] Structured data still valid (Rich Results Test)
- [ ] Revalidation checklist run (amber and red): result linked
- [ ] Marketing's yes (red only): name and date
```

### Change log

Every red change gets one row in DECISIONS.md: date, page, what changed, old URL or title, new URL or title, redirect added (yes/no), owner, 2-week and 6-week result.

---

## Quarterly keyword report

Owner: the SEO lead. Due in the first week of each quarter (January, April, July, October), shared with the CMO and the content and social team.

The same sections every quarter, so each report can be compared with the last:

1. **Summary:** three to five lines on what changed and what to do.
2. **Search performance (Ahrefs):** organic traffic, keywords in the top 3 and top 10, and the 10 biggest gains and losses by page, compared with last quarter.
3. **AI visibility:** Search Console Generative AI report and Ahrefs Brand Radar, compared with last quarter.
4. **Keyword trends:** keywords rising or falling in volume, new keywords competitors rank for and we don't (Ahrefs Content Gap against GoFundMe, Givebutter, Fundraise Up, LaunchGood, Etsy and the Afghan clothing stores), and seasonal peaks coming next quarter (for example Ramadan, Eid al-Adha, Giving Tuesday, the holiday gift season).
5. **Changes for the content and social team:** keywords to add, drop or move to another page, and topics to write about, each with an owner and a date.
6. **Keyword file:** keywords/aseel-keywords.csv refreshed, with a row in DECISIONS.md.

---

## Reference: keywords

The full list is in keywords/aseel-keywords.csv (801 keywords, Ahrefs, 14 Dec 2026). Global volume is worldwide monthly searches. KD and CPC are US figures. Refresh it every quarter and before Giving Tuesday and the holiday season.

| Side | Competitors in search |
|---|---|
| Crowdfunding and giving | GoFundMe, Givebutter, Fundraise Up, LaunchGood |
| E-commerce | Etsy, women artisan stores, Novica, gulnaaz.com, sarahsafghanclothes.com, saneens.com |

Priority: P1 and P2 are artisan e-commerce and crowdfunding guides. P3 is platform head terms (long term). P4 is Islamic giving terms (zakat, sadaqah, qurbani, fidya, kaffarah, zakat al-Fitr) and brand terms. Religious rulings pages are checked by a qualified person, named on the page.

### Main keyword per page

Every page below was checked live on aseelapp.com on 15 Dec 2026. The full keyword-to-page list is in the CSV (Target URL and URL Status columns).

**Buy Good**

| Page | Main keyword | Supporting keywords |
|---|---|---|
| / | aseel | aseelapp |
| /buy-good | gifts that give back | sustainable gifts, ethical fashion, sustainable corporate gifts |
| /shop-category/afghan-handmade-gifts | handmade gifts | unique handmade gifts, best handmade gifts |
| /shop-category/Handmade-gifts-for-her | handmade gifts for women | handmade gifts for mom, sustainable gifts for her |
| /shop-category/afghan-women-clothing | afghan dress | afghan women dress, afghan clothes, shalwar kameez women |
| /shop-category/afghan-dresses-for-women | embroidered dress | floral embroidered dress, white embroidered dress, embroidered maxi dress |
| /shop-category/afghan-dresses-for-girls | afghani dress for girl | mirror work baby frocks |
| /shop-category/afghan-wedding-dresses | afghan wedding dress | |
| /shop-category/afghan-mens-clothing | shalwar kameez men | shalwar kameez, mens shalwar kameez, white shalwar kameez |
| /shop-category/afghan-mens-coats | afghan coat | chapan, black afghan coat, vintage afghan coat |
| /shop-category/coats-handmade | afghan coat women | women's afghan coat, plus size afghan coat |
| /shop-category/afghan-jackets-cardigans | embroidered jacket | embroidered jacket womens, embroidered velvet jacket |
| /shop-category/afghan-pakol-hats | pakol hat | pakol, afghan hat, pakol cap |
| /shop-category/hazaragi-dresses | hazaragi dress | hazaragi dress design |
| /shop-category/balochi-dresses | balochi dress | modern balochi dress design |
| /shop-category/afghan-kuchi-dress | afghan kuchi dress | kuchi dress |
| /shop-category/gand-afghani-dresses | gand afghani dress | gande print |
| /shop-category/perahan-tunban-afghani | perahan tunban | |
| /shop-category/patu-afghani-shawls | afghan pattu | |
| /collections/lapis-gemstone-jewelry | lapis lazuli jewelry | lapis lazuli gemstone, real lapis lazuli jewelry |
| /shop-category/lapis-lazuli-rings | lapis lazuli ring | lapis lazuli engagement ring, lapis lazuli wedding ring |
| /shop-category/mens-lapis-lazuli-rings | lapis lazuli mens ring | men's lapis lazuli ring |
| /shop-category/womens-lapis-lazuli-rings | women's lapis lazuli ring | lapis lazuli ring women |
| /shop-category/lapis-lazuli-bracelets | lapis lazuli bracelet | lapis lazuli bracelet men, lapis lazuli bead bracelet |
| /shop-category/lapis-lazuli-necklaces | lapis lazuli necklace | lapis lazuli beads, lapis lazuli bead necklace |
| /shop-category/lapis-lazuli-pendants | lapis lazuli pendant | |
| /shop-category/natural-lapis-lazuli-earrings | lapis lazuli earrings | |
| /shop-category/boho-jewelry-sets | boho jewelry | boho jewelry for women, kuchi jewelry |
| /shop-category/bestselling-afghan-jewelry | afghan jewelry | |
| /shop-category/natural-agate-rings | agate ring | |
| /saffron | afghan saffron | buy saffron, saffron threads, saffron for sale, where to buy saffron |
| /collections/afghan-rugs | afghan rugs | afghan rug |
| /shop-category/afghan-handmade-rugs | handmade rugs | |
| /shop-category/hand-knotted-afghan-carpets | afghan carpet | |
| /shop-category/handmade-blankets-throws | afghan blanket | |
| /stories/afghan-clothing | afghanistan traditional clothing | afghanistan fashion, afghan traditional clothing |
| /stories/afghan-chapan | afghan chapan | |
| /stories/top-10-saffron-benefits | saffron benefits | what is saffron, benefits of saffron |
| /stories/top-saffron-recipes | what is saffron used for | what does saffron taste like, saffron water, saffron substitute |
| /stories/real-vs-fake-saffron-grades | real saffron | how expensive is saffron, does saffron expire |
| /stories/lapis-lazuli-afghan-stone-jewelry-meaning-history | lapis lazuli meaning | lapis lazuli benefits, lapis lazuli stone, what is lapis lazuli |
| /stories/turquoise-meaning-benefits | turquoise benefits | |

**Do Good, Campaign+ and AidOS**

| Page | Main keyword | Supporting keywords |
|---|---|---|
| /do-good | humanitarian aid | humanitarian aid meaning, humanitarian aid examples |
| /direct-aid | direct aid | |
| /campaigns | fundraiser | community fundraising, digital fundraising, charity fundraising |
| /campaigns/category/nonprofit | nonprofit fundraising | non profit fundraising |
| /start-a-campaign | start a fundraiser | |
| /stories/getting-started-with-aseel-campaign-an-easy-guide | how to start a fundraiser | how to start a charity fundraiser, how to organize a fundraiser, how to raise money |
| /stories/best-crowdfunding-platforms-transparent-humanitarian-aid | crowdfunding platforms | best crowdfunding sites, best crowdfunding platforms |
| /stories/online-fundraising-platforms | online fundraising platforms | fundraising platforms, fundraising websites |
| /stories/best-gofundme-alternative | best fundraising sites for individuals | best fundraising platforms for individuals |
| /stories/fundraising-platform-for-nonprofits | fundraising platforms for nonprofits | nonprofit fundraising software, fundraising software |
| /stories/affordable-fundraising-platform-alternatives-nonprofits | free fundraising platforms for nonprofits | |
| /stories/online-donation-solutions-nonprofits-ngos | donation form | recurring donations, donation page |
| /stories/humanitarian-aid-management-software | case management software for nonprofits | nonprofit software, humanitarian aid logistics |
| /stories/digital-beneficiary-verification | beneficiary management system | |
| /gaza | donate to gaza | gaza aid, gaza donation |
| /stories/donate-to-afghanistan | donate to afghanistan | afghanistan charity |
| /stories/afghanistan-humanitarian-aid | afghanistan humanitarian aid | |
| /grand-challenges/support-orphans | sponsor an orphan | |
| /stories/sponsor-afghan-orphans | sponsor a child in afghanistan | |
| /grand-challenges/afghanistan-winter-appeal | winter appeal | |
| /atalan | atalan | |
| /omid | omid id | |
| /ramadan (P4) | zakat al fitr | fidya, kaffarah, ramadan donation |
| /stories/how-to-give-qurbani-online-eid-ul-adha (P4) | qurbani donation | qurbani, how to give qurbani online |

**Palestine and Gaza** (researched 15 Dec 2026)

| Page | Main keyword | Supporting keywords |
|---|---|---|
| /palestine | palestinian products | palestinian gifts, buy palestinian |
| /gaza | donate to gaza | gaza aid, humanitarian aid gaza, gaza relief |
| /grand-challenges/palestine-response | donate to palestine | palestine donation, gaza donation, palestine relief |
| /stories/donate-to-gaza-with-real-proof | how to help gaza | how to help palestine, help gaza |
| /stories/donate-to-gaza-deliver-verified-aid-directly-to-families | is aid getting into gaza | who is bringing aid to gaza |
| /stories/gaza-donation-platforms-ranked-2026 | best charity for gaza | gaza charity, palestine charity |
| /stories/hunger-should-never-be-normal-what-families-in-gaza-are-facing-today | gaza hunger | gaza famine, gaza food |
| /stories/what-it-really-takes-to-bring-clean-water-to-gaza | water for gaza | |
| /direct-aid/winter-package-for-palestine | gaza winter | |
| /women-in-ai/palestine | palestinian women in tech | palestinian women |

### Overlaps to fix before optimizing

These pages compete with each other today. Fix them as red changes (see the zones).

| Overlap | Keep | Do with the others |
|---|---|---|
| Saffron | /saffron | /shop-category/afghani-saffron, /shop-category/super-negin-saffron and /collections/afghan-saffron-super-negin: canonical to /saffron, or 301 |
| Afghan dresses for women | /shop-category/afghan-dresses-for-women | 301 /shop-category/afghan-dresses-women |
| Afghan dresses for girls | /shop-category/afghan-dresses-for-girls | 301 /shop-category/afghan-dresses-girls |
| Fundraising platform for nonprofits | /stories/fundraising-platform-for-nonprofits | 301 /stories/fundraising-platform-for-nonprofits-ngos |
| Donate to Afghanistan (two stories with the same title) | /stories/donate-to-afghanistan for "donate to afghanistan" | Retitle /stories/afghanistan-humanitarian-aid around "afghanistan humanitarian aid" |
| Lapis lazuli | /collections/lapis-gemstone-jewelry for jewelry | Retitle the lapis story around "lapis lazuli meaning" (its title says "Jewelry & Decor") |
| Rugs (more than 15 categories, 4 stories) | /collections/afghan-rugs as the hub | Keep only rug types people search for. Point the rest to the hub |
| Donate to Gaza (/gaza and three stories) | /gaza | Retitle the stories around their own questions (see the Palestine table) |
| Gaza hunger (two stories with the same title) | /stories/hunger-should-never-be-normal-what-families-in-gaza-are-facing-today | 301 the copy ending in -2 |
| Qurbani (three stories) | /stories/how-to-give-qurbani-online-eid-ul-adha | Canonical or 301 the two stories with 2026 in the slug |

### Pages we don't have yet (in priority order)

Checked against every page in the sitemaps on 15 Dec 2026. Only these are missing.

| New page | Main keyword | Why |
|---|---|---|
| /stories/fundraising-ideas | fundraising ideas | 28K global, KD 26. "Fundraiser ideas" 13K at KD 12, "fundraising ideas for nonprofits" KD 2. 29 keywords. Links to /start-a-campaign. |
| /shop-category/handmade-jewelry | handmade jewelry | A parent page for handmade-necklaces, -bracelets, -earrings and -rings, which exist with no parent. 6.8K global. 13 keywords. |
| /stories/what-is-crowdfunding | what is crowdfunding | 10K global, KD 15. Ends with how to start one on Aseel. |
| /stories/peer-to-peer-fundraising | peer to peer fundraising | 3.9K global, KD 14. Our answer to Givebutter and Fundraise Up. |
| /shop-category/palestinian-olive-oil, /shop-category/nablus-soap, /shop-category/palestinian-ceramics, /shop-category/palestinian-embroidery | palestinian olive oil (1.3K, KD 9), nablus soap (KD 1), palestinian ceramics (KD 0), palestinian embroidery | Palestine launch. Low difficulty and real demand. Each needs enough products to be useful on its own; otherwise start with one Palestine collection. |
| /stories/children-in-gaza | children in gaza | 4.0K global, KD 7. With "gaza children" (7.6K, KD 20). Links to /gaza. |
| /stories/tatreez-palestinian-embroidery | tatreez | 12K global, KD 31. Links to the embroidery category. |
| Later (P4): /zakat-calculator, /stories/what-is-zakat, /stories/what-is-sadaqah | zakat calculator, zakat, sadaqah | Big volume, but LaunchGood and Islamic charities own this space. Build after everything above. Zakat al-Fitr and fidya go on /ramadan, not new pages. |

---

## Who owns what

| Area | Owner |
|---|---|
| Keywords, titles, descriptions, FAQs, these rules | Marketing (CMO) |
| URLs, redirects, canonicals, sitemaps, robots, schema, templates, fonts, speed | Product and AI team, with Marketing's yes for red changes |
| Religious rulings content | A qualified reviewer named on the page |
