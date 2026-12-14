# SEO and AI-search log

Weekly improvement runs append here: what changed, why, and what to do next. Newest at the bottom.

## Baseline (Oct 30 – Nov 4, 2026, set up by hand)
- Site launched on www.neilsmithconstruction.com (Astro on Vercel) with admin, sitemap with images, robots (AI crawlers allowed), llms.txt / llms-full.txt, GeneralContractor schema (offer catalog, founders, COR, hours, geo, sameAs LinkedIn/Instagram/Google Business Profile), FAQPage, Service, BreadcrumbList, CreativeWork, JobPosting.
- Landing pages: heavy-civil-contractor, excavation-earthworks, school-site-works, underground-utilities, tenders, equipment, fill-soil, services; areas/ city pages generated from project cities.
- Keyword-led H1s on home and main pages; AVIF + WebP images; self-hosted fonts and Lenis; inline @font-face; 0 axe violations on 10 pages; PageSpeed services page mobile 97/100/100/100, desktop 100s.
- Every old Wix URL (40 pages + 3 booking pages) has a specific 301 in vercel.json; old domain switch-over not done yet (owner will move it).
- Google Search Console + Bing Webmaster verified (company Gmail neilsmithconstructionltd@gmail.com); Google Business Profile claimed and updated (categories, description, website, services, service area).
- Competitor check: IWC Excavation, Norland/BEL/Copcan, TYBO, Jacob Bros, B&B rank for target searches; none had structured data, city pages or FAQs. Their edge: fleet/staff numbers, named client lists, news posts, directory listings.

## Nov 4, 2026 — specialty pages (by hand)
- Added 7 specialty pages built only from project records: sewer-contractor, watermain-contractor, stormwater-detention, modular-classroom-site-servicing, roadworks-curb-sidewalk, seismic-upgrade-site-works, civil-subcontractor. Each has scope, real project grid, FAQ (FAQPage schema) and CTA.
- "Explore our civil work" cards on services.html and heavy-civil-contractor.html link all specialty pages; project pages show "Related specialties"; area pages show "Specialties in <city>". Specialty titles added to Organization knowsAbout.
- 55 pages, build check clean, 0 axe violations, no horizontal scroll at 390 px.

## Nov 4, 2026 — photo and video finish (by hand)
- All 109 site photos graded for a professional look (denoise, white balance, filmic tone curve, clarity, warmth, vignette, sharpening). Same pixel sizes; WebP/AVIF file sizes kept at or below the old ones. Drawings and illustrations untouched.
- New photos from Hamid, recomposed and graded: nsc-cat-school (hero: heavy-civil-contractor), nsc-fleet (hero + gallery: equipment), nsc-valves (hero: watermain-contractor). Graduated sky filter on overcast shots.
- Large-scale heroes: gwide2 (heavy civil, now replaced by nsc-cat-school), manitoba-tanks (seismic), brig-grading (modular). 1920 px sizes added for gwide2, brig-grading, ubc-exc, stock, mhpipe.
- Home film and dig videos re-graded to match and re-encoded (AV1, HEVC, H.264) at or below previous sizes; poster regraded.
- Glowing NSC logo mark with glint on all project photo cards; stronger NSC built badge; logo hover glow. Reduced-motion respected.
- Grading pipeline: denoise → gray-world WB (60%) → levels → filmic curve + CLAHE → clarity → warmth → vibrance → vignette → unsharp. Apply to new photos only (never re-grade an already graded file).

## Nov 5, 2026 — weekly run: project depth, contact page, specialty links
- 17 thin project pages: added factual write-ups taken only from each project's scope, details and photo captions (client, year, what was built). The text also feeds llms-full.txt, so AI assistants get the same detail. Pages: agnes-supportive-housing, brighouse-elementary, brighouse-modular-addition, chilliwack-mall-redevelopment, fire-hall-12-kitsilano, florin-development, howard-debeck-secondary, james-whiteside-elementary, manitoba-yard-fuel-station, mckinney-elementary, mcroberts-secondary, north-surrey-utility-improvements, portland-loos, richmond-school-portables, tomsett-elementary, ubc-digital-design-studio, william-cook-elementary.
- Contact page: new "What to send for a bid" list and 6-question FAQ (FAQPage schema): hours, response time, locations, work bid on, safety contact, jobs. New meta description. All editable in the admin with existing block types.
- Specialty pages: added William Cook to modular-classroom-site-servicing and watermain-contractor, North Surrey to sewer-contractor, Agnes to watermain-contractor.
- Sitemap date bumped to Nov 5.
- Checks: build check clean (55 pages); no horizontal scroll at 1440/390 on 7 changed pages; axe 0 violations (contact page must be tested after its fade-in ends, otherwise axe falsely reports contrast). The sandbox blocks direct access to the live site, so live checks rely on the Vercel commit status.
- Search check: searches this week returned mostly job boards and directories (CCIB, D&B, ConstructConnect, MajorProjects, BC Hydro civil underground page), with IWC and Southwest Contracting pages. Directory and supplier listings look like a real gap for NSC.
- To confirm with Hamid: McKinney, Tomsett and James Whiteside photos show work beyond their listed scope (water services, portable pad, catch basins). The write-ups word this as "site photos also show".

## Nov 5, 2026 — professional photo finish (by hand, branch photos/pro-finish)
- Re-finished 109 real site photos from the untouched originals (commit 12c3e60~1), replacing the Nov 4 grade: calmer phone over-sharpening and noise, neutral white balance, soft highlight roll-off, gentle local contrast, tamed loud colours, light sky filter and vignette, fine output sharpening.
- Auto-levelled tilted shots (fh12-excavator, florin-excavator, jwhiteside-pad, parkcrest-crew, qe-exc) and recropped heroes to cut clutter: agnes-excavator-loading, qe-exc, ubc-shoring, tank, mhcrew.
- Not touched: drawings and illustration, film-poster, and nsc-cat-school / nsc-fleet / nsc-valves (already finished, no originals). Every file kept at or below its previous size. No generated images.

## Nov 6, 2026 — extra run requested by Hamid: careers and medium project pages
- Careers: added a project grid (Kingston Road, Guildford Park, Queen Elizabeth), a 5-question FAQ (FAQPage schema), and descriptive alt text on the career path photos.
- George Greenaway, Ladner and Parkcrest: added a paragraph each from scope and photo captions.
- Contact page changes from Nov 5 confirmed live with WebFetch.
- Google Jobs gap: the 4 open jobs have no descriptions, so no JobPosting schema is output. Needs real descriptions from Hamid.

## Nov 6, 2026 — Kingston Road drone stills (by hand)
- Pulled three clean frames (no titles or overlay lines) from NSC's own Kingston drone reel (NSC_Kingston_Sewer_Separation_v6_16x9.mp4), picked the sharpest frame in each moment and gave them the Nov 5 pro finish. New hero: kingston-aerial (wide fall view of the finished road); gallery: kingston-aerial-top, kingston-aerial-street; old hero mh2 moved into the gallery. 1920 px (video resolution, not upscaled).
- Other Desktop files checked: gpss_aerial_test.jpg is a map/satellite image (not NSC's, not used); NSC_workers_preview.jpg is a 3D render (not used). Agnes, George Greenaway, Ladner and Burnaby Childcare reels are built from photos with text overlays; ask Hamid for the original photos, and confirm Burnaby Childcare (Rowan Ave, 2024) details before adding it as a project.

## Nov 6, 2026 — Kingston originals from NSC OneDrive (by hand)
- Source: Navid's shared Kingston folders (PROJECTS/2026/Kingston Sewer Separation: Photo by month, and UEL Drone Photos, 199 DJI stills from Oct 23 2026). Scanned ~1,000 thumbnails; downloaded 9 originals.
- Kingston hero is now the full-resolution drone still DJI_..._0876 (4032 px) instead of a video frame; kingston-aerial-top/-street replaced with full-res drone stills, new kingston-aerial-corner. New ground shots: kingston-trench-crew, kingston-shoring-crew, kingston-manholes (cropped to leave out a worker without a hard hat), kingston-trench-box, kingston-finished-road. All given the Nov 5 pro finish once.
- Skipped: paving-day shots (asphalt subcontractor crew), close-ups.
- Ideas: Google Earth "before" view with the sewer route drawn on, with Google attribution, next to the drone "after"; photos from others (school districts, GCs, cities) only with written permission and credit; short website video cut from the Kingston Video folder footage.

## Nov 6, 2026 — Kingston hero film (by hand)
- New 13 s looping film at the top of the Kingston project page, from real NSC drone material only: slow push-in on the full-res drone still, ~7 s of clean drone flight from NSC_Kingston_Sewer_Separation_v6_16x9.mp4 (the overlay-free stretch), slow glide over a straight-down drone still; crossfades and a seamless loop. Files: media/kingston-film-1080-av1.mp4 (3.9 MB) and kingston-film-720.mp4 (H.264, 6.2 MB).
- Template: projects can now have an optional heroVideo {mp4, av1} (admin: "Main video", advanced). The photo stays as the poster; the film loads after the page, fades in, and is skipped for reduced-motion and data-saver users.
- The 150 s v6 edit in the Kingston Video folder is mostly a 3D map model with labels, so it was not used beyond that. Raw drone clips (no text) would allow longer, sharper films.

## Nov 6, 2026 — hero films for six more projects (by hand)
- Looping hero films (11–14 s) built only from each project's own finished site photos (slow camera moves, dissolves, seamless loop): Guildford Park (tank, gwide2, tank3, mains), Queen Elizabeth (qe-exc, qe-manholes, qe-trench, qe-sidewalk), UBC (ubc-shoring, ubc-exc, ubc-machines, ubc-chamber), Agnes (agnes-excavator-loading, agnes-bulk-excavation, agnes-manholes), Manitoba Yard (manitoba-tanks, manitoba-excavator, manitoba-trench-drain), William Cook (cook-exc, cook-strip, cook-demo, cook-pad). Files media/<name>-film-1080-av1.mp4 and -720.mp4, 3–5 MB each (bitrate capped).
- Other projects have too few wide photos for a film; add more wide shots (or raw drone clips) first.
- Next ideas raised with Hamid: labelled cutaway illustrations of what is underground (Kingston first), Google Earth before/after sliders with attribution, Kingston corridor map from NSC's drone map, all-projects aerial map, Langley yard fleet line-up drone shoot, monthly drone flights per site, half-day pro photographer.

## Nov 6, 2026 — sharper Earthwork tile, NSC logo shine (by hand)
- Home "Earthwork & excavation" tile: replaced the soft gexc photo with agnes-excavator-loading (sharp, real NSC Kobelco with NSC logo) and linked the tile to Agnes Supportive Housing.
- New: images can carry logo {x, y, s}; a soft flash and star glint plays over a real NSC logo already in the photo every 5 s (off for reduced motion). Set on agnes-excavator-loading (boom logo) and nsc-cat-school (CAT boom logo) wherever they appear. Logos are never added to machines that do not carry one (many are rentals).
- Deploys: Vercel blocked every commit from goudarzi.hamid@gmail.com and neilsmithconstructionltd@gmail.com ("commit email could not be matched to a GitHub account"). Fixed by committing as the NSC GitHub account's own commit email (see CLAUDE.md).

## Nov 6, 2026 — Kingston "Under the street" cutaway (by hand)
- New labelled cutaway illustration (media/kingston-cutaway.svg, inline SVG with title/description, "Illustration, not to scale"): section across Kingston Road showing the new storm (250–450 mm) and sanitary (250–375 mm) mains, paired precast manholes, catch basin and storm lead, storm and sanitary services, water service, hydrant and watermain tie-in, curb, sidewalk and paving, and the replaced combined sewer. Numbered markers match an 8-item list built only from the project record.
- Template: projects can have an optional cutaway {svg, title, items} (admin: "Underground illustration", advanced). Good next candidates: Guildford Park (detention tank and flow control manholes), Queen Elizabeth (forcemain realignment), Brighouse (detention tank).

## Nov 6, 2026 — three more underground cutaways (by hand)
- Guildford Park (guildford-cutaway.svg): lined detention tank built from modular chambers, flow control manhole metering to the city storm main, storm/sanitary/water/BC Hydro services to the addition, curb, sidewalk and paving.
- Queen Elizabeth (qe-cutaway.svg): addition over the old forcemain path, forcemain rerouted around it (shown as an x-ray line on the surface), twin corrugated storm pipes, sanitary and water upgrades, excavation for the addition, streetlighting, curb, sidewalk and paving.
- Brighouse (brighouse-cutaway.svg): storm and sanitary upgrade, detention tank, flow control manhole, precast valve chamber with double check valve assembly, PVC water service and new hydrant.
- Each has a numbered list built only from that project's record and photo captions; all labelled "Illustration, not to scale".

## Nov 9, 2026 — "heavy civil construction" (by hand)
- Google Business Profile: description now opens "NSC is a heavy civil construction company…"; services added under Construction company: Heavy civil construction, Civil construction, Heavy civil contractor, Road construction. Primary category stayed Construction company (Google kept it); Excavating contractor, Civil engineering company, Road construction company are additional.
- Website: heavy-civil-contractor page title/description lead with "Heavy civil construction"; new FAQ "Who does heavy civil construction in Metro Vancouver?"; company summary (llms.txt, schema) says "heavy civil construction company".

## Next ideas
- For big wide "hero" views of machinery, book a drone or pro photographer day on the largest active sites (Guildford Park, Kingston Road, Queen Elizabeth), or brief crews to shoot wide landscape shots from high ground.
- Ask Hamid which projects nsc-cat-school and nsc-fleet belong to, then add them to those project galleries with project-specific alt text.
- When new photos arrive, prefer wide, eye-level shots with crews and equipment; grade them with the same pipeline.
- Project pages are thin (~130–200 words): build fuller, factual summaries from existing details/scope/timeline; link to services and areas.
- Deepen the 7 specialty pages over time with more photos from their projects (galleries) and any new projects.
- School district page(s): SD36 Surrey, SD37 Delta, SD38 Richmond, SD40 New Westminster, SD41 Burnaby — only projects in the repo.
- Contact page is short (~120 words): add offices, hours, what to send for a bid, and FAQ.
- Careers page (~200 words): add what roles NSC hires for and how to apply, from existing content only.
- Add JobPosting descriptions once Hamid supplies them.
- Schools page already lists projects by district; a separate district page is probably not needed unless searches show demand.

## Nov 9, 2026 — home page SEO and photo text (by hand)
- Home title now leads with the company name ("Neil Smith Construction | Heavy Civil Contractor, Vancouver BC", 62 chars), because a search for the company name did not find the new site. It no longer copies the heavy-civil-contractor page title.
- Site description (home meta, Organization JSON-LD, llms.txt) now starts with "Neil Smith Construction is a COR certified heavy civil contractor in Metro Vancouver…" (150 chars).
- Home photo alt text: the five Selected projects photos and eight From the field photos now describe what is in the photo and where (taken from the project records), instead of only the project name or "NSC job site: caption". The template uses the image's own alt and falls back to the old text. The hero poster has alt text now.
- Photo check: all home photos are 1920–2560 px and sharp; no swaps needed. Softest: agnes-excavator-loading (2176 px original), mh2 and tank2.
- Open question for Hamid: Kingston Road still shows "In progress" although the drone stills show paving done in October 2026.

## Nov 9, 2026 — municipal page and "heavy civil construction" wording (by hand, Hamid's request)
- Umit Sokel hidden from the team for now (person record kept with hidden: true; untick in admin to bring back).
- New specialty page /municipal-contractor ("Municipal Infrastructure Contractor, Vancouver BC | NSC"): municipal scope and FAQ built only from project records: Kingston Road (UEL, prime; 12 manholes, 7 catch basins, 15 properties), North Surrey (City of Surrey, prime, 2020), Fire Hall No. 12, Manitoba Yard and Portland Loo (City of Vancouver, with Scott Special Projects / Scott Construction), and Queen Elizabeth forcemain reroute (New Westminster). Hero: Kingston drone still. Linked as the first specialty card on Services and Heavy Civil Contractor; it appears in the sitemap, llms.txt and the related-specialty links on those project pages automatically.
- Home hero text now starts "Heavy civil construction for Metro Vancouver and the Fraser Valley…" and says "municipalities" instead of "cities".

## Nov 9, 2026 — team and menu edits (by hand, Hamid's request)
- Moe Hosseini's role changed to Project Manager Assistant (bio adjusted to match).
- Top menu: "Team" (about.html#leadership) replaces "Markets". The Markets page is still linked from the footer, the home page and the Services pages.
- About page team section: normal top spacing (was squeezed against the section above), more room between the heading and the cards, a clear "Project team" divider line, odd last card spans full width on tablets, and the Team menu link no longer lands under the fixed menu.
- Top menu trimmed: Services, Projects, Safety, About, Team (Careers removed from the top menu; still in the footer and the home page).

## Nov 9, 2026 — team portraits, one studio style (branch team-photos, by hand)
- Team photos taken from the team page on the old site (neilsmithconstructionltd.com/team), one real photo per person (8). Each was cut out (rembg isnet-general-use), placed on the same NSC navy studio background, framed by eye position so every head is the same size and height, given the same gentle colour grade, and had background colour fringes cleaned off the hair. Faces and clothing are not altered. Script: scripts/team-headshots.py (sources were the old-site originals).
- Files media/team-<name>-{640,1280}.webp/.avif (4:5, 26–74 KB). Person records have photo set; About and home team cards now show the portrait at the top of each card.
- Second pass (Hamid's review): cut-outs redone with the BiRefNet-portrait model (natural curls for Moe, clean hair for Leah); edge colours taken from the hair itself instead of greyed; body filled solid below the chin so white shirts against white walls keep their shoulders (Moe); Navid's 362 px original enlarged 4x with Real-ESRGAN (realesrgan-x4plus, run with Hamid's approval) then lightly denoised, with a soft edge on his dark hair only; Hamid's tone lightened and made less warm at his request. All team cards are the same size (equal rows, same title size and text area).
- Third pass (Hamid's review): Hamid's skin matched to Moe's tone (skin-only colour match), his navy jacket recoloured black and light-blue shirt white inside a hand-traced shirt outline (folds kept, pin kept); Navid made more natural (Real-ESRGAN blended with his own photo plus fine skin texture); every photo's bottom edge extended so none ends in a hard line.
- Fourth pass: Justin framed further back; Justin's and Djoomart's exposure and skin tone evened out to match the team; the tablet rule that stretched an odd last card (Navid, Djoomart) to full width removed, so every card is the same size on all screens.
- Hamid's portrait (his request): brighter, fresher skin tone with lifted shadows on jaw and temples, olive cast reduced, softer hair edge.
- Hamid: pale version dialled back to a natural, warm tone (only slightly brighter than his original), shadows gently lifted.
- Hamid: hair edge blur removed; crisp strand texture, rich neutral black and a subtle gloss on the crown.

## Nov 9, 2026 — Hamid's new photo, Fred Mosavari added (by hand, Hamid's request)
- Hamid's portrait replaced with his new photo (new hairstyle): bar background removed, drink/straw removed, teal print T-shirt made plain black, Real-ESRGAN enlarge blended with the photo, neon cast and harsh overhead shadows evened out. Scripts: scripts/team-hamid-prep.py, scripts/team-hamid-composite.py (solo mode).
- New team member Fred Mosavari, Senior Estimator (order 35, after Hamid). Role text describes the job only; ask Hamid for Fred's experience/education to add. Portrait made from a 200 px photo (single Real-ESRGAN pass, gentle colour, fine texture) — soft; replace when a larger photo of Fred is available.
- Hamid asked to bring back his previous portrait (black jacket, white shirt; from b9b6266). Fred's portrait rebuilt: midtones brought down (overexposed original), local contrast on eyes/brows/mouth, tighter matte to remove the white-backdrop halo, lighter skin texture.
- Fred's portrait replaced with a larger photo he supplied (791x1024): one Real-ESRGAN pass blended with the photo, faded colour warmed to the team skin tone, contrast restored, white-backdrop halo trimmed, framed like the others.
- Fred: skin brought from very bright/faded (L 204) to a natural warm tone close to the team (L ~183, warmer).
- Fred: gentler colour correction that keeps natural skin variation, soft key light from one side, skin texture restored; framed a little further back. Justin framed a little further back too.

## Nov 10, 2026 — site-wide design and usability audit (by hand)
- Automated test of all 56 pages at 1440 px and 390 px (Playwright + axe, Edge): 0 accessibility violations, no sideways scroll, no script errors, one H1 per page. Remaining "small targets" are inline text links (allowed).
- Phone menu (home and all inner pages) now ends with a Request a bid button, Careers / Markets / Tenders / Areas we serve, and the phone number and email, like the menus on large contractor sites.
- Home: removed the 23-name project chip list under Selected projects (cluttered; the projects page lists them all). Now "23 projects across the Lower Mainland" + Browse all projects.
- Readability: all small mono labels (card fields, photo tags, footer headings, NSC badges) raised from 10.5–11.5 px to 12 px; area links in the map lists and footer social links made taller to tap.
- Heavy Civil Contractor page title: kept the parallel run's "Heavy Civil Construction & Contractor, Vancouver BC | NSC" (57 chars).

## Nov 10, 2026 — team
- Djoomart Bugubaev hidden from the website at Hamid's request (record kept with hidden: true; untick in admin to bring back).
- Project status update from Hamid: only Guildford Park Secondary, Queen Elizabeth Elementary and Agnes Supportive Housing are in progress. Kingston Road (Completed 2026), Fire Hall No. 12 and Florin Development marked Completed and moved to Cities and public works / Commercial development; present-tense wording made past tense on the project pages, home cards, municipal and underground-utilities pages. Ask Hamid for the completion years of Fire Hall No. 12 and Florin.
- Titles (Hamid's request): Hamid Goudarzi now Construction Technologist; Fred Mosavari now Civil Estimator (was Senior Estimator), text adjusted.

## Nov 12, 2026 — weekly run: Clients and partners page
- New page /clients.html ("Clients: Cities, School Districts and Builders | NSC"), generated only from the project records (Client, Prime contractor, Construction manager fields): municipalities and public owners, school districts (SD36, 37, 38, 40, 41 with city names), general contractors and construction managers (Unitech, Pro-Can, Keller, Scott Special Projects, Kinetic, Scott Construction, Wright), private owners (Allaire Circadian LLP, SmartCentres). Each client lists its projects with type, city, year and NSC's role (prime, or civil subcontractor to whom); role is left blank where the record does not say. No counts or totals. 4-question FAQ (FAQPage), CollectionPage + ItemList + BreadcrumbList schema. Stays current when projects are edited in the admin.
- Why: competitors' edge is named client lists, and AI assistants answer "who has worked for SD38 / Unitech / City of Vancouver" from pages like this. Linked from the footer (Work) and phone menu; added to sitemap, llms.txt (new "Clients and partners" section) and llms-full.txt.
- Fix: area pages and llms.txt lowercased project types ("civil works package c-028"); now only the first letter is lowercased (C-028 kept).
- Sitemap date bumped to Nov 12.
- Checks: build check clean (57 pages); clients, Burnaby and About pages at 1440/390: no sideways scroll, axe 0 violations.
- Search check: "civil contractor Vancouver underground utilities school site works" still returns directories (CCIB, ConstructConnect, BC Hydro civil contractor list) and Norland's service pages; a search for the company name did not surface the new site — the old Wix domain switch and directory listings remain the biggest gaps.

### Next ideas
- Link the clients page from About and the civil-subcontractor page body (admin text).
- Ask Hamid for completion years of Fire Hall No. 12, Florin and UBC (shown without a year).
- Project pages remain 120–250 words; add facts only when Hamid supplies them (quantities, durations).
- Experience (Hamid's correction): NSC's experience goes back to 1970; 2018 is the incorporation year. Hero stat now '50+ years in heavy civil · since 1970'; home statement, home and About story text and timelines (new 1970 entry, 2018 'Incorporated'), About facts, heavy civil page, projects page stat, Google description (site meta + Organization JSON-LD) and the AI summary (llms.txt) all say 50+ years since 1970. JSON-LD foundingDate stays 2018 (the legal record).
- Google Business Profile description updated (Nov 13, 2026, with Hamid's approval): now leads with 50+ years of heavy civil experience since 1970, incorporated 2018; services, clients and COR line kept. Pending Google review at time of saving. Opening date left empty.
- Hamid: don't mention when the company was founded. Removed the founding/incorporation year (2018) from home and About story text and timelines, About facts (now 'Founders: Neil Smith and Dennis Frederickson'), heavy civil page, AI summary and Organization JSON-LD (foundingDate dropped). Experience since 1970 stays.
- Google Business Profile description re-saved without the founding year ('Started by Neil Smith and Dennis Frederickson'); pending Google review.
- Hamid: experience goes back to 1966 (not 1970). All 14 mentions changed (hero stat, statement, story text/timelines, About facts, heavy civil page, projects stat, meta description, AI summary).
- Google Business Profile description re-saved with 1966 and no founding year; pending Google review (the earlier 1970 version had gone live).
- Hamid: experience is now '35+ years', with no year anywhere. Stats (home, projects), statement, story titles ('Built on 35+ years in the field.'), About facts, meta description, AI summary updated; 1966 timeline entries removed; Neil's personal history now 'decades'.
- Google Business Profile description re-saved with '35+ years of heavy civil experience' and no year; pending Google review.

## Nov 13, 2026 — four Guildford Park photos from Hamid
- New (already published/edited by NSC, so resized only, not re-graded): guildford-watermain-valves (crew on fire/domestic water mains with gate valves), guildford-tank-pad (graded tank excavation), guildford-tank-modules (crew on detention tank modules and liner), guildford-bulk-excavation (CAT and Kubota on bulk excavation for the addition). Matched to Guildford Park by site, fence, field and NSC-logo machines.
- Used: first four photos of the Guildford Park gallery; home 'From the field' (replace mains and gwide2); home Site preparation tile (replaces gwide); School Site Works hero (replaces tank2).
- Hamid confirmed all four new photos (including the water-main and bulk-excavation shots) are from Guildford Park.
- More Guildford photos from OneDrive (DATABASE/Photos/Advertisement/Guildford, 36 files): picked 8 full-resolution phone originals and gave them the Nov 5 natural finish once (scripts/guildford-finish.py): guildford-nsc-fleet (Kobelco, Kubota, CAT lined up), guildford-tank-excavation, guildford-liner-install, guildford-hauling, guildford-bulk-excavation-wide, guildford-site-overview, and full-res replacements for guildford-tank-modules and guildford-bulk-excavation. Skipped footing/formwork shots (likely other trades' crews) and low-res snapshots.
- Placement: Guildford gallery now opens with 10 new photos; home story photo is the NSC fleet line-up; home Guildford project card uses the tank modules photo.
- Fred Mosavari: portrait replaced with his new full-resolution photo (OneDrive, Moe's Crew folder, IMG_9363), team style with light skin correction only, framed to match the team.

## Nov 16, 2026 — why "heavy civil construction" still doesn't show the new site (by hand)
- Measured: a search for "heavy civil construction Vancouver BC contractor" returns NSC — but the OLD Wix site (www.neilsmithconstructionltd.com, title "Neil Smith Construction Ltd. | Heavy civil construction Vancouver | …", self-canonical, DNS still at Wix). A site: search for neilsmithconstruction.com returns no pages. So Google ranks the old domain and has little or nothing indexed from the new one. On-site work cannot fix this; the old domain must 301 to the new one (Vercel domain + Wix DNS + Search Console Change of Address). Hamid said "Not yet" on Nov 9; asked again today.
- Home title and hero chip now use the exact phrase the old site ranks for: "Neil Smith Construction | Heavy Civil Construction Vancouver" (60 chars), so the ranking carries over cleanly once the old domain redirects.
- Tools: Semrush connector has no API units; Vercel connector needs team authorization for nsc19; Search Console needs sign-in.
- SEO checklist run on all 57 built pages (title, description, H1, heading order, image alts, JSON-LD, canonical, Open Graph, Twitter card, vague links, thin pages, duplicates): everything passed except descriptions without a call to action. New metaDesc() in src/lib/util.mjs appends a short one in the search description when it fits in 160 chars ('Request a bid: 604-644-5884.' / 'Request a bid.' / 'See the scope and photos.' / 'Apply today.'); 30 pages gained one, 24 already use the full length. 404 page is noindex on purpose.

## Nov 16, 2026 — motion upgrade, preview A (branch motion, not live)
- Home: new "Under the street" scroll scene (src/components/Xray.astro, driven by home.js): the road lifts, the old combined sewer shows, the new storm and sanitary mains draw in, paired manholes and catch basins drop in, services and water reach each property, the road closes. Facts and numbers only from the Kingston Road record; labelled "Illustration, not to scale". Static, fully visible drawing for reduced motion.
- Page transitions on every page (native cross-document View Transitions): new page wipes up from the ground; a project card photo grows into the project page hero.
- First-visit opening on the home page (once per session, CSS only): NSC mark, a horizon line, then the screen splits open onto the hero.
- Tested: build check, axe 0 violations on all 57 pages, no sideways scroll or console errors at 1440 and 390 px. Lighthouse not run yet.

## Nov 16, 2026 — motion upgrade, preview B (branch motion, not live)
- Motion pack appended to home.js and site.js (off for reduced motion and data-saver): 3D tilt with glare on service tiles, project cards, team portraits and audience cards; magnetic Request-a-bid buttons; scroll pipe on the right edge of the home page (wide screens) with one manhole per section; client strip and field photos lean with scroll speed; animated contour lines behind the statement and contact sections; gallery photos open with a curtain wipe; project heroes get parallax and a rising title; cutaway illustrations assemble piece by piece when scrolled to.
- Fixed an older bug found while testing: the home contact form showed 'NaN' at the top (the number counter also matched the form's data-to email attribute). Still on the live site until this branch is published.
- Tested: build check; axe 0 violations on 57 pages; no sideways scroll or console errors at 1440 and 390 px; clicking a project card navigates correctly with the transition. Lighthouse on this computer: home 72 (live site 65 in the same run), Guildford project page 92 (live 93), so no measurable speed cost.

## Nov 16, 2026 — story opening removed (Hamid did not like it)
- The one-line scroll story (blue circle, single line through six chapters) was tried as the home page opening and reverted the same day; the home page is back to the short logo opening + hero film. Hamid's new style reference: wearebulletproof.com.

- Nov 16 2026: Logo (menu and footer) and the Projects page "Home" link now go to the clean home address instead of /index.html.

- Nov 16 2026: Home page: (1) as you scroll, the hero film shrinks into a centred card with four site photos around it; (2) "Under the street" is now an interactive 3D model of the Kingston Road sewers (three.js, loaded only near the section; source scripts/under3d.src.mjs, rebuild with npm run build:3d) instead of the drawn scroll scene. Text and numbers from the Kingston project record.

- Nov 16 2026: Home hero collage: two Queen Elizabeth site photos (qe-excavator-site, qe-watermain-crew; source PROJECTS/2024/Queen Elizabeth School/Pictures/202412, finished with scripts/qe-finish.py) replace the Guildford fleet and manhole close-up; both also added to the Queen Elizabeth gallery.

## Nov 17, 2026 — search and AI check (by hand)
- Measured: Google now shows at least one page from the new domain (Brighouse project); the old Wix domain still carries the brand searches. Other sites give conflicting facts that AI answers repeat: ZoomInfo ("Niel Smith Construction", phone 604-537-5797, old website, "over 40 years"), NSC job postings on BCJobs/CareerBeacon/Job Bank ("more than 50 years", old website).
- On-site: llms.txt and llms-full.txt now carry official company facts (name variants, official website, previous address, office phone, offices, 35+ years, COR) and say these are the current details when listings disagree. Organization data: alternateName variants and the previous website in sameAs (new setting previousSite, in the admin). About page: new "Quick facts about NSC" questions section (7 answers from repo facts) with FAQPage data.
- Still needed off-site (Hamid): redirect the old Wix domain; fix ZoomInfo and the job postings (35+ years, new website, 604-644-5884); request indexing in Search Console; BC Hydro civil contractor list.

- Nov 17 2026: Justin McCormack hidden from the team (Hamid).

- Nov 17 2026: Leah Yauck bio now mentions her B.IT (Hamid).

## Nov 19, 2026 — weekly run: internal links to Clients and Areas
- Project pages (all 23): the related links at the bottom now include "Who we built for" (owner, prime contractor and construction manager from the project record, each linking to its entry on /clients.html) and "Area" (Civil work in <city> → that city's area page). Generated from the project fields, so they stay current when projects change in the admin. Why: ties each project to its client and city in the site's link graph, which search engines and AI assistants use to answer "who has NSC built for in <city>".
- About (Company facts) and Civil Subcontractor (Overview) now link to Clients and partners (planned last week). Sitemap date bumped to Nov 19.
- Checks: build check clean (57 pages; every client anchor exists); Agnes, Kingston, About and Civil Subcontractor at 1440/390: no sideways scroll, axe 0 violations.
- Search check: "excavation contractor Richmond BC underground utilities" returns IWC, directories (BBB, HomeStars, BC Hydro civil contractor list); "Neil Smith Construction heavy civil" returns no NSC result in the top results. Off-site work (old Wix domain redirect, directory listings) is still the biggest gap.

### Next ideas
- Show the client's other projects as a sentence on each project page ("NSC also built … for SD38").
- Per-school-district sections with photos on the School Site Works page.
- Ask Hamid for completion years of Fire Hall No. 12, Florin and UBC.

## Nov 24, 2026 — instant page loads and tidier text
- Speculation Rules (src/components/Speculation.astro, in the head of every page): when a visitor hovers or starts tapping a link to another page of the site, Chrome and Edge load it in the background so it opens instantly; admin, API, files and new-tab links excluded. No analytics on the site, so background loads are never counted as visits. Verified in Chrome: the next page arrives pre-fetched.
- text-wrap: pretty on paragraphs, list items and captions (home.css, project.css): no single orphan word on the last line of text.
- Checks: build check; axe 0 violations on 57 pages at 1440 and 390; Lighthouse mobile (local) home 91 and Services 91, accessibility/best practices/SEO 100.
- Trend notes (Nov 2026): Google AI Overviews and AI Mode lean on the Google Business Profile for local answers (complete every field, photos, reviews); AI answers cite sources that change month to month, so consistent facts across all listings matter more than any single page.

## Nov 24, 2026 — old Wix domain now redirects to the new site
- neilsmithconstructionltd.com and www.neilsmithconstructionltd.com added to the Vercel project as 308 permanent redirects to www.neilsmithconstruction.com (path kept, then the existing old-URL redirects in vercel.json map to the new page). Domain stays registered at Wix; only DNS changed (A 216.198.79.1, www CNAME to Vercel). The domain had no email records.
- Tested: home, /about-us, /projects, /contact and /services on both old hosts end on the right new page with 200; https certificate issued.
- Search Console (neilsmithconstructionltd@gmail.com): old domain verified as a Domain property by a TXT record at Wix; Change of address to www.neilsmithconstruction.com filed, validation passed ("This site is currently moving", started Nov 24, 2026).
- Keep: the domain registration, the three DNS records and the Vercel redirect for at least 12 months (to Nov 24, 2027). The Wix Premium site plan is no longer needed.
- Still to do off-site: update links on Google Business Profile, LinkedIn, Facebook, Instagram, job postings and directories to the new address.

## Nov 24, 2026 — after the domain move: Search Console check and wording (by hand)
- Tested all 40 old Wix page addresses in vercel.json through the old domain: every one ends on the intended new page with 200.
- Search Console, new site (as of its Nov 15 data): sitemap read Nov 23, 56 pages found; 49 pages indexed, 7 "Discovered - currently not indexed" (civil-subcontractor, clients, municipal-contractor, stormwater-detention, watermain-contractor, projects/brighouse-modular-addition, projects/florin-development). Indexing requested for all 7 by URL inspection. Last 28 days: 22 clicks, 731 impressions, average position 28; top queries are the company name, "civil contractor", "heavy civil contractor".
- Site wording now that the old address forwards: Organization sameAs no longer lists the old address (it is a redirect to this site, not a separate profile); llms.txt and llms-full.txt say the earlier address "now forwards to this website"; About quick facts answer says the same. Admin label for the Previous website field updated.
- Checks: build check passed (57 pages).

### Next ideas
- Re-check Search Console in 2-3 weeks: the 7 pages indexed, and the old domain's queries appearing under the new site.
- Bing Webmaster Tools: confirm the new site is verified there and look at its index coverage (IndexNow already pings on each production build).
- Off-site links to the new address: Google Business Profile, LinkedIn, Facebook, Instagram, job postings (BCJobs, CareerBeacon, Job Bank), ZoomInfo, directories.

## Nov 25, 2026 — AI visibility audit (by hand, Hamid's request)
- Site checks passed: robots.txt allows 21 search/AI crawlers; every page has its full text in raw HTML (490-1,670 words on the pages checked, one H1, alt text on all content photos); llms.txt/llms-full.txt; GeneralContractor, Service, FAQPage, BreadcrumbList JSON-LD. No site changes needed this round.
- Assistant test (web search used by AI assistants, Nov 25): site:neilsmithconstruction.com returned no pages; brand searches answered from Job Bank ads ("50+ years", old site) and ZoomInfo ("Niel Smith Construction", Delta, 604-537-5797, old site, "over 40 years"); NSC not named for "heavy civil contractor Metro Vancouver sewer separation..." or "underground utilities contractor Richmond BC" (BBB, Marclay, Volker Stevin, Norland, BC Hydro list instead).
- Found the likely source of the Delta address and 537 number: the BC Hydro Registered Civil Contractor List entry for NSC (Dennis Frederickson, 604 537 5797, 105-130 English Bluff Rd., Delta, V4M 2M8, link to neilsmithconstructionltd.com). Hamid confirmed (Nov 25) the Delta address and 537 number are out of date: BC Hydro to be asked to update website, phone (604-644-5884) and address (Richmond head office).
- Bing Webmaster (company Google account): 33 of 56 pages indexed; all 56 submitted by URL Submission today (accepted). AI Performance: 3 Copilot citations (Nov 17). IndexNow: Bing answers 403 UserForbiddedToAccessSite for the site's key although the key file is served correctly; Yandex, Seznam and Yep accept it. Until fixed, submit to Bing by hand after big changes.
- Audit page for Hamid with ranked fixes and paste-ready text (BC Hydro email, ZoomInfo facts, job-ad About paragraph, review request): https://claude.ai/artifact/HiQNehgoXLf19k2DUjKmts

### Next ideas
- Recheck Dec 26, 2026: Bing indexed count, site: search, the same five assistant questions.
- Bing Site Move for the old domain (needs the old domain verified in Bing: DNS record at Wix or import from Search Console).
- Try a fresh IndexNow key if Bing still refuses the current one.
- Job descriptions from Hamid for the 4 open roles, so JobPosting markup (Google Jobs) can be added.

## Nov 26, 2026 — weekly run: repeat-client sentences on project pages
- Project pages: after "About the project", one sentence per owner, prime contractor or construction manager that NSC has other projects with, e.g. "Neil Smith Construction has also built for School District No. 38 (Richmond) on William Cook Elementary School, …" or "… has also worked with Unitech Construction Management on …". Generated from the Client / Prime contractor / Construction manager fields (src/pages/projects/[slug].astro, clientsOf), so it stays current with the admin; no counts. 16 of 23 project pages gained one or two sentences; the rest have a one-off client. Why: shows repeat work in plain, visible text (the strongest trust signal for school districts and GCs), and gives search engines and AI assistants direct links between related projects and the client's entry on /clients.html.
- Sitemap date bumped to Nov 26.
- Checks: build check passed (57 pages); Tomsett, Guildford Park and Portland Loos at 1440/390: no sideways scroll, axe 0 violations. Live-site fetch and Search Console not reachable from this run (network blocked); last production deploy was Ready.
- Search check: "school site works contractor BC" results are dominated by tender listings (CanadaBuys, ConstructConnect: site works/earthworks packages for SD schools); "civil contractor Vancouver sewer separation" returns City of Vancouver pages and contractor project pages (Aplin Martin, Norland). Project pages with plain scope and client names are what ranks here, which supports this week's change.

### Next ideas
- Per-district photo cards on School Site Works (the district list there is text only).
- Ask Hamid for completion years of Fire Hall No. 12, Florin and UBC.
- Re-check Search Console (7 pages requested for indexing Nov 24; old domain's queries moving over).

- Nov 27 2026: quick SEO check of the home page scored 95/100; added twitter:title, twitter:description and twitter:image (same values as Open Graph) to every page head (Sub.astro, index.astro). Logo left as JPG (3 KB; also used as icon and in Organization data).

## Nov 27, 2026 — "Under the street" as a full-screen scroll scene (branch underworld, not live)
- Hamid's reference: igloo.inc. The home page's 3D model section is rebuilt as a pinned, full-screen 3D scene: scrolling flies the camera through six chapters (Street, Cut, Storm, Sanitary, Water, Restored). Pale closed street at the start and end, dark glass underground with glowing mains, moving beads along each main, drifting dust, corner captions whose headings resolve letter by letter, a chapter rail (click to jump) and a Skip link. NSC's own look and pipe colours; nothing copied from the reference site.
- Text and numbers only from the Kingston Road project record (lede, scope, facts). Captions are real page text.
- Files: scripts/under3d.src.mjs (rebuild with npm run build:3d), src/components/Under3D.astro, home.css (.uw rules replace .u3), home.js loader. Bundle 551 KB, still loaded only when the section is near.
- Fallback (reduced motion, no WebGL, no JavaScript): a Kingston photo and the six captions as a grid; no pinning.
- Checks: build check; no console errors; axe 0 violations on the home page at 1440 and 390 in live and reduced-motion modes; no sideways scroll; pin releases cleanly. Lighthouse mobile on this computer: 68-76 for the branch and 77 for the live site in the same run (the 3D file is not loaded in the first view).
- Not done: bloom post-processing and true refractive glass from the plan were replaced by lighter glow shells and translucent materials, to keep phones smooth.

## Nov 30, 2026 — Request a bid web form (branch bid-form, by hand, Hamid's request)
- New "Request a bid form" block (src/components/BidForm.astro, sent by public/assets/bid.js) at the top of the Contact page (contact.html#bid). Every "Request a bid" button (menu, footer, page CTAs) now opens it. Fields: request type; name and email (required), company, phone; project name, location, role, tender closing date, expected start, drawings link, work needed; details. Project questions hide for subcontractors/suppliers. Honeypot field against spam.
- Sends through Web3Forms (free, 250 submissions/month) to the address the access key was created for; key goes in Admin -> Site settings -> Web form key (settings field formKey). Without a key, or if the service fails, the visitor's email app opens with the request filled in (the old behaviour). The home page contact form uses the same sender.
- Checks: build check passed; contact form at 1440/390: axe 0 violations, no sideways scroll, no console errors; a test submission (service mocked) sends every field with a subject like "Bid / tender request – <project> – <company>".

- Nov 30 2026: Home "Under the street" 3D scene: the fire hydrant is now a proper yellow hydrant (base flange with bolts, barrel, bonnet, operating nut, two hose outlets and a pumper outlet facing the road) instead of a plain cylinder and ball (Hamid). scripts/under3d.src.mjs, rebuilt with npm run build:3d.

- Nov 30 2026 (branch fittings, not live): "Under the street" 3D scene gets technical details, drawn schematically: bell joints along the sanitary, storm and water mains; wye fittings where services leave the sewer mains, and inspection-chamber risers at the property line; tapping saddles, brass corporation stops, curb stops and service boxes on the water services; a hydrant tee with concrete thrust block, gate valve with valve box and a bend under the hydrant; the two watermain tie-ins shown as a gate valve and coupling onto the existing (grey) main; manholes with precast section joints, cone top, grade rings, ladder rungs and benching; catch basins with frame, grate and hooded outlet. No new labels or claims.

- Nov 30 2026 (branch fittings, not live): photo tank3 (Guildford Park detention tank modules being stacked; used on the home page, Services and the Guildford gallery): the worker bending among the module stacks (no hard hat visible) removed by Hamid's request; filled from the same photo's module surface. All sizes re-saved, each smaller than before. Not re-graded.

- Nov 30 2026: photo tank (home page Guildford Park feature, the big photo with the Bulk excavation / NSC crew / Detention tank / Liner labels): the worker standing on top of the tank module stacks under the excavator bucket (top left) removed by Hamid's request; filled from the house wall, railing and roof edge behind him. All sizes re-saved, each smaller than before. Not re-graded. (The earlier fix the same day was to a different photo, tank3.)
- Nov 30 2026: two sessions edited photo tank at the same time and the live files ended up mixed (different framing per size). Rebuilt all 7 sizes of tank from the untouched original (dd03b82) with the worker on the module stacks filled from the house behind him, and applied the same fill to guildford-tank-modules (same shot, same pixel grid; used on School Site Works and the home page). No crop, not re-graded, every file smaller than before.
- Nov 30 2026 (branch service-fittings, not live): "Under the street" 3D service connections get more fittings: on every sanitary and storm service a 45° bend after the wye, joints, an inspection tee with riser fitting at the property line and a flexible coupling onto the existing building sewer (grey stub to the house); on every water service a joint, and a brass compression coupling onto the existing private service (grey stub). Schematic, no new labels.

## Nov 30, 2026 — IndexNow key and short project pages (by hand, Hamid's request)
- IndexNow: new key 70b5fb3af8f2f0566abefd9c05d59c4a (public/70b5fb3af8f2f0566abefd9c05d59c4a.txt, scripts/indexnow.mjs); Bing refused the first key with 403. Old key file kept.
- Site-wide check of 56 indexable pages: titles, descriptions, one H1, alt text, JSON-LD and social tags all pass. Short pages: Chilliwack Mall (269 words), Florin (313), UBC (347), Fill Soil (310).
- Added facts from NSC's own job records (OneDrive PROJECTS folders; no amounts, claims or names of individuals): Chilliwack Mall: Buildings C and E, mechanical trenches. Florin: Coquitlam frontage works on Clayton Street and the lane north of Shaw Avenue (water main extension and hydrant, catch basins, perforated drains, streetlights, curb and gutter, sidewalks, letdowns, paving), 2023-2025. UBC: 2360 East Mall, connections to the existing building, sanitary service tie-in cleanout, 2024. Completion years Florin 2025 and UBC 2024 to be confirmed by Hamid before publishing.
- Fill Soil left as is until Hamid confirms the offer is current.

## Nov 30, 2026 — three guide pages and competitor check (by hand, Hamid's request)
- Competitor check (Jacob Bros, Matcon, Norland, JJM, Windley, Jakes, Quattro, Kingston): NSC's site is ahead on every on-site measure (home text 1,731 words vs 150-900; full GeneralContractor data vs basic or none; llms.txt; 56 sitemap pages vs 3-24). Competitors win on third-party presence: BC Hydro list, CCIB, BBB, D&B, YP, Indeed, long company histories, Google reviews.
- New guide pages (navKey guides, linked from the matching service pages; FAQPage + BreadcrumbList data; in sitemap and llms.txt): sewer-separation-guide (Kingston Road example), stormwater-detention-guide (Guildford Park and Brighouse), modular-classroom-site-guide (Ladner, Brighouse modular, Richmond portables). Facts only from the project records.
- Checks: build check (60 pages); guides and Sewer Contractor at 1440/390: no sideways scroll, no broken images, axe 0 violations.
- Off-site to do (Hamid): Google reviews and photos; free profiles on CCIB, D&B, BBB (listing only), YP.ca, Bing Places, Apple Business Connect; ask clients and GCs to name and link NSC on project pages; LinkedIn posts per finished project; ZoomInfo and job ads.

- Nov 30 2026: short addresses without .html (e.g. /sewer-contractor) now 308-redirect to the page for the 12 pages that had none (specialty pages, Clients, the three guides). New entries added in vercel.json; existing redirects unchanged.

## Nov 30, 2026 — listings brought in line (by hand, Hamid's request, through Chrome)
- Google Business Profile: 18 NSC site photos uploaded (JPG copies of site photos already on the website, kept in .claude/gbp-photos); description edit that was stuck since mid-November re-saved and approved (35+ years, no year). Reviews: 4 five-star, star-only; no replies (Hamid: reply only when the reviewer wrote a comment).
- Bing Places: listing created by import from the Google profile, weekly sync on; verified, "pending publish" (Bing says 7-12 days).
- Facebook page: bio replaced ("over 40 years... Peden Industries" removed; 35+ years, services, COR), phone 604-537-5797 -> 604-644-5884, website link -> www.neilsmithconstruction.com. Address there already said Richmond.
- LinkedIn company page: overview replaced with the standard long description, website -> new address, phone 604-644-5884 added.
- Still open: ZoomInfo, job ads, Apple Business Connect, CCIB, D&B, BBB, YP.ca (each needs an account in NSC's name); BC Hydro reply.
- Nov 30 2026 (later): BBB free profile form filled (Excavating, Utility and Road Contractors) for Hamid to submit; Apple Business: existing Apple Maps entry claimed, name/website/postal code corrected, waiting on Hamid's verification documents; Yellow Pages free listing done by Hamid. D&B skipped: the Canadian site has no online D-U-N-S request form (the online tool is US-only). CCIB dropped (it is the Canadian Council for Indigenous Business, not a construction directory).
- Nov 30 2026 (end of day): Hamid submitted the BBB profile (BBB "thank you" page shown) and the Apple Business location (brand "In Review" at Apple; about text, 4 photos, hours, phone 604-644-5884, website neilsmithconstruction.com, category General Contractor). Yellow Pages listing confirmed added by Hamid.
- Nov 30 2026: old job ads checked: Job Bank 49475618, BCJobs 1642029 and CareerBeacon 3324690 have all expired, so the "50+ years / old website" text is no longer live there (use the standard About paragraph in new ads). ZoomInfo profile still wrong (Niel, Delta, 604-537-5797, old site); its update form needs Hamid's own email, name, phone and an emailed code.
- Dec 1 2026: Apple Business rejected the registration on Nov 30 ("organization name ... contains a trademark violation"; "doesn't qualify"), blocked neilsmithconstructionltd@gmail.com and deleted the organization (emails in that Gmail). Online support needs a working Apple Business login, so the route is the Apple Business phone line, Canada 1-866-902-7144 (support.apple.com/119895). Next registration: use a company email (nscltd.ca) as the Apple Account, legal name exactly as incorporated, incorporation certificate + business licence.

## Dec 1, 2026 — cursor, 3D pipe crossings, photo safety review (by hand, Hamid's request)
- Home page: the excavator cursor is removed (script, styles and markup); the normal browser cursor is back.
- "Under the street" 3D model (scripts/under3d.src.mjs, rebuilt): no pipe passes through another. Sanitary services to the far side now run under the storm main and then rise (sanitary main set slightly deeper for clear space); the storm lead on the water-main side leaves the catch basin above the water main and then drops to the storm main; catch basins shortened so they sit above the water main; water services moved clear of the catch basins and manholes. Checked numerically (65 pipe runs, none closer than 0.2 except intended joints) and on screenshots.
- Photo safety review of all 133 site photos: 13 photos showing crew in an unshored trench or excavation, or beside/under an excavator bucket or hanging load, are removed from the site and their files deleted from public/media: nsurrey-excavator, nsurrey-trench-pipe, nsurrey-lateral, qe-trench, qe-storm, qe-pipelay, mh2, mhpit, mhcrew, pipes, ubc-chamber, brighouse-chamber, tomsett-pipe-crew. Do not re-add them.
- Replacements (all existing NSC photos): kingston-manholes (same two manholes, nobody in the excavation) for mh2; kingston-shoring-crew and kingston-trench-crew (crew inside trench shoring) for mhcrew, pipes and qe-trench, including the Safety page, Careers and Services heroes; agnes-manhole-shoring on the home field strip; nsurrey-manhole as the North Surrey hero and home card; brighouse-hydrant as the Brighouse Elementary hero; guildford-watermain-valves and agnes-bulk-excavation on the Careers cards.
- Not reviewed: the hero films (video). The 18 photos uploaded to the Google Business Profile on Nov 30 should be checked against the list above.
- Checks: build check passed (60 pages); axe and layout audit on all 60 pages at 1440 and 390.


## Dec 1, 2026 — "Under the street" 3D: excavator, dump truck and crew (branch `site-crew-3d`, for review; not live)
- New Blender models in the home page's 3D scene: a 25-tonne tracked excavator in NSC's yellow and black (no maker's name), a tandem dump truck, five schematic crew figures (white hard hats, royal blue vests with yellow-green stripes), a trench box, spoil pile, pipe length, cones and barricades. The NSC sticker (from the real 16x16 sticker print file) is on both sides of the boom, on the truck doors and box, and on the back of every vest.
- They work in chapter 02 "Cut" (dig, swing, load the truck; spotter signals; pipe layers and labourer at the shored trench), fade out for the three underground chapters, and return in 06 "Restored" (excavator parked, truck pulls away loaded, cones and shoring gone). No new text on the page.
- Safety in the scene follows the Dec 1 photo review: nobody inside the bucket's reach or beside the tracks, spotter on the sidewalk, trench shored.
- Source: `blender/` (scripted; `npm run build:models` writes `public/assets/site3d.glb`, 341 KB, and `blender/site.blend`). Scene code: `scripts/under3d.src.mjs` (bundle 572 KB -> 653 KB). The model file loads only after the scene has started; if it fails, the scene runs as before. Reduced motion still gets the photo.
- Truck is plain white for now: waiting for Hamid's photo of the real NSC truck to match colour and sticker position (one value, `BODY` in `blender/parts/truck.py`).
- Checks: build check passed (60 pages); Playwright at 1440 and 390 for chapters Street, Cut, underground and Restored; 60 fps with and without the models; axe unchanged from the live site (only the existing "region" notice); Lighthouse mobile unchanged (the 3D files are not loaded during page load).
- Same day, second pass on the branch (Hamid's request): an open trench along the storm main with two trench boxes and a ladder (the road is now laid in strips so the piece over the trench lifts out; the trench stays faintly visible through the underground chapters and closes for "Restored"); caution tape on posts round the trench; a cone line and tapers closing the near lane, with barricades; one-lane traffic in the far lane taken in turns under two flaggers with STOP/SLOW paddles, and three plain passing cars. The dump truck now backs up behind the excavator in the closed lane, and the excavator swings over the closed side, never over traffic. The spoil pile is gone (soil goes into the truck). Models and crew now stand on the road surface (0.15 above the scene's zero). Model file 439 KB.
- Published to master and cms on both repos the same day after Hamid reviewed the branch preview (commit 6e54a5c); checked live at 1440 and 390 with no console errors.
- Dec 1 2026 (later, Hamid's request): chapter 02 caption in "Under the street" reworded. Title "One sewer becomes two." -> "Combined sewer separation."; text now says the existing combined sewer carried sanitary flow and stormwater in a single pipe and was replaced with a new sanitary main and a new storm main laid side by side, manholes in pairs (all from the Kingston Road project record). Checked at 1440 and 390. The sewer separation guide page still has the heading "One pipe becomes two." (not changed).

## Dec 2, 2026 — pages close to page 1 (by hand, Hamid's request)
- Search Console, last 90 days: "civil contractor" avg position 4.9, "municipal infrastructure contractor" 7.0, "heavy civil contractor" 13.8, "civil contracting delta" 25.7, "bulk earthworks bc" 27, "heavy civil construction" 41.6, "civil contractors vancouver" 43.5. Equipment-rental and Chilliwack/Smithers/Sparwood queries are not NSC customers; ignored.
- Heavy Civil Contractor: new "Heavy civil work by type" section linking real projects and the three guides. Municipal Contractor: new "City of Vancouver facilities" section (Manitoba Yard, Fire Hall 12, Portland Loos) plus the prime street contracts. Excavation & Earthworks: new "Bulk excavation" section (Guildford Park, Agnes, UBC, George Greenaway). Facts only from the project records.
- Checks: build check (60 pages); the three pages at 1440/390: no sideways scroll, no broken images, axe 0 violations.
- Next: re-check these positions in Search Console in 4-6 weeks.

## Dec 4, 2026 — "Where we work" map (published Dec 4 after Hamid's review)
- The abstract city sketch and long text list (home, areas index, about) are replaced by a real map of the Lower Mainland with one pin per city. Choosing a city shows its projects with photos. Orange pin = work underway. Built from the projects' city field, so it follows the admin; a city without a position in `GEO` (`src/components/Region.astro`) appears as a button at the map's edge.
- Map drawing: `scripts/region-map.py` writes `public/assets/lower-mainland.svg` from OpenStreetMap data (credit line under the map). Every project and city-page link is still in the HTML.
- Home section height: 1838 -> 1335 px at 1440, 2166 -> 1425 px at 390.
- Checks: build check (60 pages); axe 0 violations on all pages at 1440 and 390; no sideways scroll at 1440/900/390/360; keyboard arrows work. Phone loading measured 12 times each against master: no difference (first paint about 1.5 s, hero text about 2.9 s in both). Lighthouse mobile is unstable on the home page with or without the map: it lands on either about 97-100 or about 91. Master landed high in 5 of 9 local runs, the map version in 1 of 10, so PageSpeed may show about 91 more often after this goes live; no part of the map was found to cause it.
- Idea: the hero paragraph's fade-in is what makes the home page's largest text count late on phones (Lighthouse swings between 1.0 s and 3.3 s). Showing it at once would fix that.

## Dec 4, 2026 — phone and tablet polish (by hand, Hamid's request)
- Reviewed the live site at 1440 and 390 and scanned all 60 pages at 1440/768/390/360 for cut-off text.
- Fixed: project photo galleries left gaps and had tiny tap targets before photos loaded (all project pages); "Lower Mainland" cut off on Projects (phone and tablet); company name cut off in the header and the Civil Subcontractor headline cut off at 360 px; the Projects and Markets filter bar now follows the section you are in and stops at the end of the list instead of covering the footer; empty box in the home timeline; phone number no longer splits over two lines; NSC badge no longer sits under the Guildford button on phones.
- Home page line with a project count reworded to "Projects across the Lower Mainland" (no project totals rule).
- New redirects: /projects.html and /areas.html (were 404).
- Checks: build check (60 pages); axe 0 violations at 1440 and 390; no sideways scroll.
- Waiting on facts from Hamid: bonding, insurance and WorkSafeBC details, which owners and general contractors ask for when they prequalify a contractor.

## Dec 4, 2026 — visibility check and fact corrections (by hand, branch `seo-dec4`)
- Corrected facts published Nov 30. UBC Digital Design Studio: removed "connections to the existing building" and "sanitary service tie-in" (NSC's contract excludes pipe supply and tie-ins); now lists the contract scope, and "site servicing" became "utility trenching". Chilliwack Mall: removed site servicing and service connections from the scope; now lists footings, slab base, mechanical trenches and soil disposal.
- Florin: off-site scope checked against the engineer's 2023-2025 field reviews and confirmed; added Rochester Ave, Guilby St and the stormwater retention trenches.
- Reworded two guide answers and the Portland Loos line so they say only what the project records show.
- Sitemap: pages and projects changed since Nov 27 now carry their own date (`_updatedAt` in the JSON). Admin saves don't write this field, so update it when editing content by hand.
- Google: 56 indexed in the Nov 29 report, 0 "crawled, not indexed"; the three Nov 30 guides are also indexed (checked one by one). Last 28 days 32 clicks, 1.16K appearances, avg position 26 (Nov 24: 22, 731, 28.2). Bing: 37 indexed (was 33).
- Google profile photos ARE public (the photo manager shows only the logo). `brighouse-chamber` and `tomsett-pipe-crew`, on the Dec 1 safety-removal list, are among them: waiting for Hamid's OK to remove. Bing Maps shows postal code V7C 4V4; should be V7C 4R9.
- Update, Dec 4 (Google profile): with Hamid's OK, `brighouse-chamber` and `tomsett-pipe-crew` were removed. The branded excavator fleet picture was uploaded as the cover photo; Google showed it as pending, and Search still showed the manhole picture. The photo manager lists all photos (with delete buttons) right after an upload, but only the logo on a fresh load.
- Checks: build check (60 pages); six changed pages at 1440/390: no sideways scroll, axe 0 violations.

## Dec 4, 2026 — one header for every page (published Dec 4 after Hamid's review)
- The home page and the other pages had two different headers and two different phone menus. Both now use `src/components/Nav.astro` (styles and script inside it). Top links still come from the admin.
- New Services panel: road, excavation, water, storm and sewer pages as layers of a street, the other service pages by type of work. It follows the service pages, so each is now linked from every page.
- Desktop: phone number in the bar. Phone and tablet: full menu with Call and Request a bid always visible.
- Keyboard: Enter opens, Tab moves in, Escape closes and returns focus. The page behind does not scroll while the menu is open.
- Checks: build check (60 pages); axe 0 violations at 1440 and 390, also with the menus open; no sideways scroll or cut-off text at 1440/768/390/360.

## Dec 4, 2026 — company history date corrected (Hamid)
- Neil Smith passed away in 2025, and Dennis Frederickson has led the company since 2021 (the site said 2022 for both). Corrected on About (story, timeline, FAQ), the home page (story, timeline) and Dennis's bio.

## Dec 7, 2026 — Google profile cover check (scheduled task)
- Maps and Search both still lead with the "Setting manholes" picture; the cover slot still showed "Add a cover photo".
- Uploaded the no-text fleet picture (`.claude/gbp-photos/cover-fleet-no-text.jpg`) once as the cover. Straight after, and again on a fresh load, the cover slot still showed "Add a cover photo", and the new picture was not in the list, so the upload may not have taken.
- The gallery held FOUR copies of the branded fleet picture (two "2 days ago", two "1 week ago"; each checked in the viewer). Deleted both "2 days ago" copies. Kept the first "1 week ago" copy. The last "1 week ago" copy (end of the list) is still there: that delete was blocked by a permission check during the automated run.

## Dec 14, 2026 — site audit and two small fixes (by hand, Hamid's request)
- Audit of all 59 indexable pages: titles, descriptions, one H1, alt attributes, canonicals, JSON-LD, sitemap, redirects and 404 all pass. Semrush had no API units, so no volumes or backlink counts.
- Fixed: home page share title (og:title, twitter:title) now matches the page title instead of only the company name. The stormwater detention guide and the modular classroom guide had links from only 2 pages each; added links from Services (two sections) and the School Site Works FAQ.
- Found, not changed: short pages (Fill Soil 192 words; city pages Chilliwack, Coquitlam, Delta, Burnaby; projects Chilliwack Mall, North Surrey, Agnes, Manitoba Yard, Fire Hall 12). BBB category pages and the BC Hydro civil contractor list lead most searches for sewer, utility and excavation contractors: check the BBB profile is live in the right categories. Correction, same day: NSC IS on BC Hydro's registered civil contractor list (Lower Mainland & Fraser Valley; Dennis Frederickson, 604 644 5884, Richmond address, link to www.neilsmithconstruction.com), so no follow-up is needed there.
- Dec 14 2026: Hamid asked ChatGPT (incognito) for "heavy civil construction companies in BC" twice; NSC was not named. The answers list the province's largest builders (Kiewit, Ledcor, PCL, Flatiron) and firms with many outside mentions, and cite the BC Hydro list and industry directories. Being on the list is not enough; what is missing is outside mentions of NSC (client and general contractor project pages, directories, news, reviews) and full Bing coverage (37 of 59 pages on Dec 4).
- Ideas: prequalification page (waiting on bonding, insurance, WorkSafeBC facts); guides for watermain installation and seismic upgrade site works; JPG share image.
- Checks: build check passed (60 pages). No screenshots taken (two text links and head tags only).
- Dec 14 2026 (later, Hamid's request "do everything you can"): the BC Hydro listing is now stated on the site, with a link to BC Hydro's list: a new FAQ on Heavy Civil Contractor, About and Civil Subcontractor, a line in About's company facts, and a line in llms.txt and llms-full.txt. Source: BC Hydro's own page, read Dec 14 2026 (entry "Neil Smith Construction Ltd.", Lower Mainland & Fraser Valley). If NSC ever leaves that list, remove these lines.
- Bing coverage could not be checked from outside (Bing's public `site:` search returned unrelated results); check Bing Webmaster Tools. Every production build already sends all sitemap addresses to IndexNow.
- Checks: build check passed (60 pages). No screenshots taken (text in existing FAQ and list blocks).
