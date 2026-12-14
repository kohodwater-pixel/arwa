# Build notes — project proposal, Ministry of Foreign Affairs building — v01

Date: 2026-12-14. Status: DRAFT for Creative Director / quality review. Not approved by the client.

- Source: `_originals/client-uploads_2026-12-14/otlobny_project-proposal_fakeeh-hospital_2025-2026_original.pdf` (26 pp., 780 × 540 pt). The text layer has broken lam-alef ligatures and split letters; wording below follows the rendered pages, not the text layer.
- Brief: `brief_mofa-project_2026-12-14.md` plus the Creative Director's task of the same day, including the later addition (OTLOBNY wordmark placed on the uniform photos).
- Output: `otlobny-emaar_project-proposal_mofa_ar_v01.html` (editable source) → `…_v01.pdf` (23 pp., 780 × 540 pt, Tajawal embedded). Built by `_work/build_mofa_v01.py`; layout check `_work/check_layout_v01.cjs`; uniform logos `_work/uniform_logo_v01.py`.

## 1. Page map (old → new)

| New | Content | From old page(s) |
|---|---|---|
| 1 | Cover: title, contract badge «مدة العقد 3 أشهر قابلة للتمديد», company name, lockup v03, ministry-name slot, client's building photo | 1 (layout family), new photo |
| 2 | نطاق الأعمال: building photo + «مبنى وزارة الخارجية والمكوّن من 6 أدوار مع السطح» + الدور الأول … الدور السادس، السطح | 14 |
| 3 | الأهداف (6 goals) | 15 (top half) |
| 4 | كوادر المشروع: one table, total 10, plus total figure | 11–12 (replaced) |
| 5 | الهيكل التنظيمي (rebuilt) | 13 (replaced) |
| 6 | النظافة (10 items) | 4 |
| 7 | خدمات الضيافة (3 duties) — NEW, agency wording | — |
| 8–9 | الصيانة المدنية (1 of 2, 2 of 2) | 2, 3 |
| 10 | الصيانة الكهربائية | 6 |
| 11 | الصيانة الإلكترونية | 7 (top) |
| 12 | مكافحة الحشرات والقوارض | 5 (top) |
| 13 | ري جميع المزروعات والأشجار | 5 (bottom) |
| 14 | خطة إدارة المشروع | 8 |
| 15 | خطة إدارة الموارد البشرية | 9 |
| 16 | خطة إدارة المخاطر | 10 |
| 17 | خطة الطوارئ | 16 |
| 18 | الاجتماعات | 15 (bottom half) |
| 19 | حركة السير | 17 |
| 20 | نماذج الزي — عمال النظافة | 18 |
| 21 | نماذج الزي — عاملات النظافة | 25 |
| 22 | نماذج الزي — فني الصيانة | 22 |
| 23 | Closing: lockup (reversed), «شكراً لكم», company name, contact details from brand-context §1 | — (new) |

Old pages dropped: 7 bottom (mechanical), 11–12 (old staff tables), 13 (old org chart), 19, 20, 21, 23 (technician variants), 24 (cleaner illustration variant), 26 (second female sample).

## 2. Removed content and why

| Old page | Removed | Why |
|---|---|---|
| 1 | «بالمدينة المنورة» in the title | City / branch not confirmed (instruction 2) |
| 1 | "OTLOBNY Mantinance & Cleaning Co." and «شركة اطلبني للصيانة والنظافة والتشغيل» | Replaced by the registered-name lockup v03 and «شركة اطلبني اعمار للصيانة والنظافة» (instruction 1); no English company name invented |
| 1 | «12 شهر ميلادي» | Contract is 3 months, extendable (instruction 3) |
| all | Fakeeh logo; old OTLOBNY logo with old descriptor | Replaced by the ministry-name slot and lockup v03 (instruction 4) |
| 7 | Whole «الصيانة الميكانيكية» block: (1) تشغيل وصيانة وإصلاح جميع أجهزة تكييف الهواء في المرافق مثل أجهزة التسخين والتهوية بمختلف أنواعها؛ (2) اصلاح وصيانة محطات رفع وطرد مياه المجاري وتوفير الصيانة الوقائية لمحطات رفع مياه المجاري؛ (3) صيانة الأبواب الحديدية والنوافذ الحديدية؛ (4) توفير أجهزة المعدات والانابيب بأنواعها والوصلات الحديدية؛ (5) اجراء الفحوصات واتباع الإجراءات والعمليات الأساسية … بأعلى كفاءة ممكنة | Mechanical maintenance deleted (instruction 8) |
| 7 | Ghost duplicate «الصيانة الالكترونية» behind the mechanical heading | Stray layer in the source |
| 11–13 | All old roles and counts (مشرف موقع 3، مساعد ادارى، منسق مكتب المساعد، مشرف/مشرفة نظافة، مراقب مستندات، عامل نظافة 31، عاملة نظافة 42، مشرف النقل والاقامة، المراسل، النجار، الدهان، عامل تركيب بلاط، فني اجهزة، فني نظام إدارة المبنى، الكهربائي، فني الضغط المنخفض، فني مصاعد، وحدة صيانة المبنى، فني تبريد وتكييف، فني شيلرات، فني غازات طبية، السباك، فني محطة التناضح العكسي، مشغل كاميرات مراقبة، حمالة، مغسلة، حارس امن) | Staff is exactly the five roles, total 10 (instruction 7) |
| 14 | البدروم، الطابق الأرضي، الأول … التاسع | Building is 6 floors plus roof (instruction 6) |
| 15 | «مدير المنطقة – كادر المشروع»؛ «المهندسين»؛ «المراقبين»؛ «الفنيين» as meeting attendees | Roles that do not exist in the new team |
| 18–26 | Six of nine uniform sample pages (19, 20, 21, 23, 24, 26) | Reduced to one page per role the team needs; no waiter image exists in the old deck, so there is NO hospitality uniform page |

No scope sentence in cleaning, civil, electrical, electronic, pest control or irrigation was specific to a hospital (no medical gases, medical waste or patient areas appear in those blocks — medical gases appeared only in the old staff table), so none was removed on that ground.

## 3. Changed wording and why

Spelling throughout: hamzas restored (اعمال → أعمال، الاسطح → الأسطح …), «علي» → «على», «مبني» → «مبنى», «الي» → «إلى», «الالكترونية» → «الإلكترونية», commas added between long clauses. These are orthographic only. Substantive changes:

| Where (new page) | Old | New | Why |
|---|---|---|---|
| 1 | مشروع صيانة ونظافة مبني مستشفى الدكتور سليمان فقيه بالمدينة المنورة | مشروع صيانة ونظافة مبنى وزارة الخارجية | Instruction 2 |
| 6 | ومباني … في جو معقم …وما تشملها | ومبانٍ … وما تشمله | Grammar |
| 8 | التي تنتج عنها تسريب المياه | الناتجة عن تسرب المياه | Grammar (sentence did not parse) |
| 8 | صيانة لجميع الأنواع النجارة | صيانة جميع أنواع النجارة | Obvious typo |
| 10 | وابقائها … الكيابل | وإبقاؤها … الكابلات | Grammar / typo |
| 10 | وقطبان التوصيلات ومرحلة الوقاية | وقضبان التوصيلات ومرحلات الوقاية | Obvious typos |
| 10 | في أي وقف | في أي وقت | Obvious typo |
| 10 | ساعة واحدة | لمدة ساعة واحدة | Grammar |
| 11 | heading «الصيانة الالكترونية» | «الصيانة الإلكترونية» | Typo (instruction 8) |
| 11 | إزالة التربة من داخل وخارج الكابل | إزالة الأتربة من داخل وخارج الكابل | Obvious typo («الكابل» kept as written — client to confirm if «الكبائن» was meant) |
| 12 | مع مراعات عدم استخدام | مع مراعاة عدم استخدام | Typo |
| 14 | …ويتم عمل بها اسقاطات لكافة مواقع العمل للمباني المشمولة بالعقد والرفع للمشرف علي العقد… | Split into two bullets; «…لكافة مواقع العمل بالمبنى المشمول بالعقد، ورفعها للمشرف على العقد…» | One building now, not several; the original sentence was broken across a page layout |
| 15 | يقوم الكادر الإداري المساند بالمتابعة الإدارية… | يقوم مشرف الموقع بالمتابعة الإدارية… | No administrative staff in the team; the site supervisor is the only role who can do this — AGENCY WORDING, client to confirm |
| 16 | …والعمل علي تغييرها والمتطلبات واعتمادها… | …والعمل على تغييرها وفقاً للمعايير والمتطلبات، واعتمادها… | Phrase missing in the original; restored from the identical sentence in the project-management plan |
| 17 | ويتم التواصل مع مدير المشروع | ويتم التواصل مع مشرف الموقع | The company has no project manager in the new team — AGENCY WORDING, client to confirm |
| 17 | من قبل المهندس المختص | من قبل فني الصيانة المختص | No engineer in the team |
| 18 | عمل اجتماعات أسبوعية مكون من مدير المنطقة – كادر المشروع ويشمل: مدير المشروع. المهندسين. المراقبين. الفنيين. | عمل اجتماعات أسبوعية يحضرها: مدير المشروع من الجهة المالكة. مشرف الموقع. ممثل الشركة. | Attendees as instructed; only roles that exist |
| 20–22 | الألوان المعتدة | الألوان المعتمدة | Typo |
| 20–22 | من الامام علي اليمين [old logo image] | من الأمام على اليمين: شعار اطلبني | Logo now shown on the photo itself; text only in the bullet |
| 20–22 | من الأمام علي اليسار يطبق شعار [Fakeeh logo] | من الأمام على اليسار: شعار وزارة الخارجية | Instruction 9; text only (no logo file) |
| 20–22 | من الخلف يتم كتابة اسم المشروع صيانة ونظافة مستشفى الدكتور فقيه. | من الخلف: يتم كتابة اسم المشروع «صيانة ونظافة مبنى وزارة الخارجية» | Instruction 9 |
| 22 | heading «الفنيين» | «فني الصيانة» | One technician only |
| headers | «نماذج الـــزي», «النظافـــــة», «خطــة الطــوارئ» | no kashida stretching | Tatweel used as letter-spacing; not used |

Added (agency wording, client to confirm): p7 «خدمات الضيافة» — تقديم الضيافة للموظفين والزوار؛ تجهيز قاعات الاجتماعات وخدمتها؛ المحافظة على نظافة وترتيب أركان الضيافة. p23 «شكراً لكم». p20–22 caption «صورة توضيحية» and «من الأمام / من الخلف». Footer line «مشروع صيانة ونظافة مبنى وزارة الخارجية» on interior pages.

## 4. Assumptions

- Header label «نبذة عن المشروع» kept for the service pages, «الخطط العامة للمشروع» for the plans (both the client's own wording).
- Contact details on p23 are exactly brand-context §1: +966 54 955 5514 (tel/WhatsApp), info@otlobny.co (approved 2026-11-28), otlobny.net. Address not printed.
- Female uniform: p25 sample (long-sleeved, longer jacket) chosen as the more modest of the two; p26 (short sleeves) dropped.
- Male cleaners: p18 (two-piece orange) chosen over p24 (an illustration that already carries the OLD logo); technician: p22 chosen (no third-party marks or watermarks, unlike p19 "Lazer" watermark and p21 brand text on the chest).
- Scope breadth (main power stations, telephone exchange, roads, irrigation) is kept as in the old deck although the team has one technician — the brief notes this as an open point.
- Civil item «صيانة شاملة لجميع المضخات والصمامات والضواغط ونفاخات الهواء… ومكافحة الحريق» was under civil in the old deck and is kept there; it is mechanical in nature — client to confirm it stays now that mechanical is deleted.

## 5. Ministry logo slot

Fixed box **140 × 56 pt (49.4 × 19.8 mm)**, identical on the cover (white band, left of the lockup) and in every interior header (left of a hairline divider, lockup to its right); CSS class `.slot`, attribute `data-slot="ministry-logo"`. It holds «وزارة الخارجية» in Tajawal Bold 18 pt navy until the official file arrives; the file should be placed contained (not stretched) in that box. Nothing was traced from the building photo; the emblem visible on the façade sign in the photo is part of the client's photograph and was not retouched.

## 6. Uniform logos (client addition)

Real wordmark `04-identity/02-logo/otlobny-emaar_logo_wordmark-{white,colour}_ar_v01.svg` (wordmark alone), rasterised from the SVG, placed on the wearer's right chest (viewer's left) of the FRONT view only; backs untouched. Width ≈ 8 cm in garment terms (estimated from body width). Fabric shading multiplied in, light blur to match each photo, no halo. Orange two-piece: white; beige jacket: colour; dark coverall: white (small, reads as a chest patch). Before/after crops: `_work/uniform-logo/before-after_*.png`; in-layout check: `_work/uniform-logo/in-layout_p20-22.png`. The low-resolution technician and female photos were upscaled ×3 and ×2 before placement.

## 7. Checks run

- `check_arabic_pdf.py … --expect "وزارة الخارجية" --expect "شركة اطلبني اعمار للصيانة والنظافة" --expect "مشروع صيانة ونظافة مبنى وزارة الخارجية"`: PASS; fonts Tajawal Regular / Medium / Bold / ExtraBold only. (First run FAILED on p2: the ▲ roof glyph fell back to LiberationSans-Bold; replaced by an inline SVG; re-run PASS.)
- Term search, PDF text and HTML: 0 for فقيه، سليمان، مستشفى، الميكانيكية، مساعد (any)، Mantinance، Fakeeh، المدينة، البدروم، التاسع، مهندس، المراقب، مدير المنطقة، ميلادي. "12": one hit in PDF text and HTML visible text = the page number of p12; other HTML hits are CSS values and `data-page="12"`.
- Staff total 10 in the table, the total figure (p4) and the org-chart total (p5); org nodes 1 + 4 + 2 + 2 + 1 = 10 (asserted in the build script).
- Layout script: no content overflow, no text under 9.5 pt (scope body 10.5–12 pt, plan text 13.5 pt, footer 9.5 pt), nothing outside the page. Arabic line-height 1.6–1.75, letter-spacing 0, Western numerals.
- Every page viewed at 110 dpi and on contact sheets `_work/contact-sheet_v01_{1,2,3}.png`.
