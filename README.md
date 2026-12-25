<a href="https://portfoliobadhann.vercel.app"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/hero-tall-still.webp"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/hero-wide-still.webp"><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/hero-tall.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/hero-wide.webp" width="100%" align="top" alt="HARSH BADHAN in wide bone lettering on black, in front of a 3D lattice. A small robot called Blip stands on the last letter. The name breaks into dust, then snaps back into place. I build systems that pull signal out of noise. Open to internships, Summer 2027. Patiala, Punjab."></picture></a><a href="https://www.linkedin.com/in/harshbadhann"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/links-1-tall-still.webp"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/links-1-wide-still.webp"><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/links-1-tall.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/links-1-wide.webp" width="25%" align="top" alt="LinkedIn"></picture></a><a href="https://leetcode.com/u/harshbadhann/"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/links-2-tall-still.webp"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/links-2-wide-still.webp"><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/links-2-tall.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/links-2-wide.webp" width="25%" align="top" alt="LeetCode"></picture></a><a href="https://portfoliobadhann.vercel.app"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/links-3-tall-still.webp"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/links-3-wide-still.webp"><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/links-3-tall.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/links-3-wide.webp" width="25%" align="top" alt="Portfolio"></picture></a><a href="mailto:hbadhan050@gmail.com"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/links-4-tall-still.webp"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/links-4-wide-still.webp"><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/links-4-tall.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/links-4-wide.webp" width="25%" align="top" alt="Email"></picture></a>

I'm a Computer Science undergraduate at Thapar Institute. I train models that make a judgement call, then wrap them in interfaces people actually want to use. The numbers in the panels below come from each project's own tests and data. Tap a panel to open it.

<br>

<a href="https://github.com/harshbadhann2/payledger"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/payledger-tall-still.webp"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/payledger-wide-still.webp"><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/payledger-tall.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/payledger-wide.webp" width="100%" align="top" alt="Payments hit one wallet at the same moment and queue at a lock. The balance counts down as each one is paid, and the rest are refused in orange."></picture></a>

### A payments API that cannot double-spend

In its race test, <!--pl-n-->100<!--/pl-n--> payments of <!--pl-each-->150<!--/pl-each--> paise hit one <!--pl-top-->10,000<!--/pl-top-->-paise wallet at the same moment. Exactly <!--pl-ok-->66<!--/pl-ok--> succeed, <!--pl-no-->34<!--/pl-no--> are refused, and the ledger still sums to zero. <!--pl-tests-->42<!--/pl-tests--> integration tests run against real PostgreSQL.

`Java` `Spring Boot` `PostgreSQL` `Flyway` `Testcontainers`

**[Source ↗](https://github.com/harshbadhann2/payledger)**

<details>
<summary><b>Open it up:</b> two payments, one balance</summary>
<br>

**The noise.** Two payments that read the same balance at the same moment can both pass the check and both spend it. A client that retries after a timeout can charge the same customer twice. Neither bug shows up while requests arrive one at a time.

**The signal.** Every payment runs in one transaction that locks both wallets with `SELECT ... FOR UPDATE`, lower id first, and only then reads the balance. A companion test forces the same race without the lock, and the wallet ends at −150.

**Decisions I would make again**

1. Stored no balance column. A balance is the sum of its ledger entries, so it can never drift from its history.
2. Locked wallets in ascending id order. If A→B and B→A each locked the payer first, they could deadlock.
3. Made the ledger append-only in the database itself: triggers reject `UPDATE`, `DELETE` and `TRUNCATE`.
4. Claimed the idempotency key first, inside the payment transaction. Ten requests with one key create one payment.

</details>

<br>

<a href="https://codf-bice.vercel.app"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/codf-tall-still.webp"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/codf-wide-still.webp"><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/codf-tall.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/codf-wide.webp" width="100%" align="top" alt="A lime scanner line. Files slide through it in 3D and come out converted: .py to .pdf, .md to .docx, photo to text, .docx to .pdf, 4 MB to 98 KB, .pdf to .md."></picture></a>

### Student file conversion on a 512 MB budget

Put in the file you have, take out the file you need. Six tools turn code into highlighted PDFs, move between Markdown, Word and PDF, resize photos for forms, and read text out of scans. No account, and every file is deleted after 15 minutes.

`React` `Vite` `Node.js` `Express` `LibreOffice` `Docker`

**[Try it live ↗](https://codf-bice.vercel.app)** · **[Source ↗](https://github.com/harshbadhann2/codf)**

<details>
<summary><b>Open it up:</b> six tools, one small server</summary>
<br>

**The noise.** Converting a file for a submission usually means handing it to an ad-riddled site that keeps a copy on a server you will never see. The work itself is not hard; the trust problem is.

**The signal.** A React frontend on Vercel calls an Express API that ships as a Docker image on a free 512 MB instance, with LibreOffice, Tesseract and Python inside.

**Decisions I would make again**

1. Ran heavy conversions through a queue with one worker slot, so two never run side by side. Past the queue you get a clean 503, not a crash that drops everyone’s work.
2. Checked uploads by their first bytes, not only the extension, so a file renamed to .pdf never reaches a converter.
3. Wrote uploads to disk and streamed results back. Buffering 10 MB per upload is a real cost on 512 MB.
4. Swept old files as well as timing them, because timers are lost on a restart.

</details>

<br>

<a href="https://github.com/harshbadhann2/FAKE-REVIEW-DETECTION-SYSTEM"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/reviews-tall-still.webp"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/reviews-wide-still.webp"><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/reviews-tall.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/reviews-wide.webp" width="100%" align="top" alt="Thousands of reviews as dots. They start mixed, then the model sorts them into written by a machine and written by people. The orange dots are its mistakes."></picture></a>

### Explainable ML for Amazon review authenticity

Half the reviews were written by people, half by a machine, and they look the same. On <!--fr-n-->8,087<!--/fr-n--> reviews it had never seen, my model got <!--fr-acc-->89.87%<!--/fr-acc--> right. Every dot is one of those reviews, stacked at its real score, and the orange ones are the <!--fr-miss-->819<!--/fr-miss--> it missed.

`Python` `scikit-learn` `SHAP` `Flask` `React`

**[Source ↗](https://github.com/harshbadhann2/FAKE-REVIEW-DETECTION-SYSTEM)**

<details>
<summary><b>Open it up:</b> why the simple model won</summary>
<br>

**The noise.** Language models made fake reviews cheap and fluent, so the star average, the only signal most buyers use, quietly stops meaning anything.

**The signal.** A TF-IDF model tuned with grid search over a balanced corpus of <!--fr-all-->40,432<!--/fr-all--> reviews. I compared it with a four-model voting ensemble, and the tuned Logistic Regression won and shipped.

**Decisions I would make again**

1. Let test accuracy decide instead of assuming that the ensemble would be better.
2. Shipped Logistic Regression because it also gives a confidence score, which hard voting cannot.
3. Trained on a perfectly balanced corpus, so accuracy reflects skill and not a majority-class shortcut.
4. Saved a SHAP explainer beside the model. An accusation without an explanation is worse than none.

</details>

<br>

<a href="https://github.com/harshbadhann2/ai-screening-workflow"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/screening-tall-still.webp"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/screening-wide-still.webp"><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/screening-tall.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/screening-wide.webp" width="100%" align="top" alt="One card per applicant is dealt and turned over. The verdicts that match mine line up above a row of empty cards for always saying Reject. The AI wins by one card."></picture></a>

### Evaluation-first LLM applicant scoring

Gemini scores each application against a rubric and writes its verdict back to the Sheet. I judged <!--sc-n-->20<!--/sc-n--> applicants by hand to see how far to trust it: we agreed on <!--sc-ok-->12<!--/sc-ok-->, or <!--sc-okp-->60%<!--/sc-okp-->. Always answering Reject would have matched <!--sc-no-->11<!--/sc-no-->, so a person still decides.

`Gemini API` `Google Apps Script` `Google Sheets` `Gmail`

**[Source and full results ↗](https://github.com/harshbadhann2/ai-screening-workflow)**

<details>
<summary><b>Open it up:</b> one card better than nothing</summary>
<br>

**The noise.** An LLM will produce a confident score for anyone. A number that looks authoritative proves nothing until it is measured against a person, and proves little until it is measured against a baseline.

**The signal.** An Apps Script trigger sends each application to Gemini with a rubric and a fixed verdict rule, forces JSON back, and records the result on the same row. The test set then compares it with my own verdicts: <!--sc-okp-->60%<!--/sc-okp-->, against <!--sc-nop-->55%<!--/sc-nop--> for always answering Reject.

**Decisions I would make again**

1. Measured against a baseline before trusting the number, and published the small edge instead of hiding it.
2. Tracked the direction of the misses. The AI rates higher than I do, so it is too lenient to screen alone.
3. Forced JSON at temperature 0, so every run returns a score, a verdict and a reason.
4. Kept the rubric behind a flag, so any prompt change can be measured again on the same test set.

</details>

<br>

<a href="https://portfoliobadhann.vercel.app/#craft"><picture><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/main/assets/marquee-tall.svg"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/main/assets/marquee-wide.svg" width="100%" align="top" alt="Machine learning, full-stack, explainable AI, Node.js, Python, Docker, interface engineering, NLP"></picture></a><a href="https://portfoliobadhann.vercel.app/#craft"><picture><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/main/assets/drum-tall.svg"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/main/assets/drum-wide.svg" width="100%" align="top" alt="A wheel of 24 skills, from React and Next.js to PostgreSQL, scikit-learn and Git. Under each one, the projects that used it."></picture></a>

<br>

<a href="https://leetcode.com/u/harshbadhann/"><picture><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/main/assets/leetcode-tall.svg"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/main/assets/leetcode-wide.svg" width="100%" align="top" alt="LeetCode problems solved, split by difficulty, with a dot for every day of the past year. My longest streak is marked in lime."></picture></a>

LeetCode so far: <!--live-->**263** solved · **94** days in a row at best · checked every day, last change 2026-12-23<!--/live-->

<br>

### Earlier

- [Zoom Clone](https://github.com/harshbadhann2/Zoom-Clone) — video meetings on Next.js and FastAPI, [live here](https://harsh-zoom-clone.vercel.app)
- [Sales Performance Analysis](https://github.com/harshbadhann2/superstore-sales-analysis) — PostgreSQL, SQL, Python
- [AI Car Marketplace](https://github.com/harshbadhann2/AI-CAR-MARKETPLACE) — Next.js, Prisma, MongoDB, Gemini API
- [Face Recognition Attendance](https://github.com/harshbadhann2/FACE-RECOGNIZATION-ATTENDANCE-SYSTEM) — Python, OpenCV, Tkinter
- [Housing Society Management](https://github.com/harshbadhann2/Housing-Society-Management-System) — React, TypeScript, Supabase
<!--showcase-->
<!--/showcase-->
<br>

<a href="mailto:hbadhan050@gmail.com"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/contact-tall-still.webp"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/contact-wide-still.webp"><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/contact-tall.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/contact-wide.webp" width="100%" align="top" alt="Have something worth building? Let’s talk. hbadhan050@gmail.com. Blip waves from the top of the words. Open to internships, Summer 2027. Open to relocate anywhere in India."></picture></a>

[hbadhan050@gmail.com](mailto:hbadhan050@gmail.com) · [LinkedIn](https://www.linkedin.com/in/harshbadhann) · [LeetCode](https://leetcode.com/u/harshbadhann/) · [Resume (PDF)](https://portfoliobadhann.vercel.app/resume.pdf) · [Ask Blip about my work](https://portfoliobadhann.vercel.app)

<details>
<summary>How this page is made</summary>
<br>

No templates and no third-party widgets. Every panel is code in [`studio`](https://github.com/harshbadhann2/harshbadhann2/tree/main/studio): the animated ones are filmed frame by frame in headless Chrome, and the skill wheel and the LeetCode year are plain SVG. Phones get their own layout, and motion stops if your device asks for less of it.

Each day a GitHub Action reads LeetCode and my project repos, updates the numbers, and films a panel again when its data changes.

</details>
