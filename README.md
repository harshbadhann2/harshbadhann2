<a href="https://portfoliobadhann.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/hero-dark.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/hero-light.webp" width="100%" alt="HARSH BADHAN spelled in 3D blocks. The blocks then rearrange into a skyline of 406 days of LeetCode submissions and GitHub contributions."></picture></a>

**Each block above is one day of my last 58 weeks.** When my name falls apart, the taller blocks are the busier days: amber for LeetCode, green for GitHub. A week has seven days and a pixel letter has seven rows, so the same blocks can do both.

I'm Harsh, a Computer Science student at Thapar Institute, Patiala. I build full-stack products and the machine learning behind them, then measure whether they work. The four scenes below run on each project's own results.

<a href="https://www.linkedin.com/in/harshbadhann"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/deck-1-dark.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/deck-1-light.webp" width="25%" alt="LinkedIn"></picture></a><a href="https://leetcode.com/u/harshbadhann/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/deck-2-dark.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/deck-2-light.webp" width="25%" alt="LeetCode"></picture></a><a href="https://portfoliobadhann.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/deck-3-dark.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/deck-3-light.webp" width="25%" alt="Portfolio"></picture></a><a href="mailto:hbadhan050@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/deck-4-dark.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/deck-4-light.webp" width="25%" alt="Email"></picture></a>

<br>

## coDF

<a href="https://codf-bice.vercel.app"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/codf-dark.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/codf-light.webp" width="100%" alt="Blocks of code fly off one page and land as a PDF, then as a Word file, then as Markdown."></picture></a>

**Paste code, get a clean PDF. Turn that PDF into Word, and the Word file into Markdown.** coDF highlights 190+ languages, reads text out of screenshots, and squeezes a photo into the "between 20 KB and 50 KB" that admission forms ask for. Heavy jobs wait in line, so the whole thing stays up on a 512 MB server.

`React` `Vite` `Node.js` `Express` `LibreOffice` `Docker`

**[Open the live app](https://codf-bice.vercel.app)** · <!--codf-->[First version's code](https://github.com/harshbadhann2/coDF-by-BADHAN-)<!--/codf-->

<br>

## Fake Review Detection System

<a href="https://github.com/harshbadhann2/FAKE-REVIEW-DETECTION-SYSTEM"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/reviews-dark.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/reviews-light.webp" width="100%" alt="300 real product reviews as blocks, pulled apart by the model into generated and genuine, with a decision boundary between them."></picture></a>

**Tells real Amazon reviews from computer-generated ones with <!--fr-acc-->89.9%<!--/fr-acc--> accuracy, on <!--fr-n-->8,087<!--/fr-n--> reviews it had never seen.** The 300 blocks are real reviews from that test set, placed by the model's own score. A block on the wrong side of the fence is a real mistake. SHAP then shows which words tipped each decision.

`Python` `scikit-learn` `SHAP` `Flask` `React`

**[See the code](https://github.com/harshbadhann2/FAKE-REVIEW-DETECTION-SYSTEM)**

<br>

## LLM Screening AI Workflow

<a href="https://github.com/harshbadhann2/ai-screening-workflow"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/screening-dark.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/screening-light.webp" width="100%" alt="Test applicants drop into a 3 by 3 grid that compares my verdict with the AI verdict. Agreements turn green and disagreements turn pink."></picture></a>

**A Google Form comes in, Gemini scores it against a rubric, and the verdict lands in the Sheet and my inbox.** I judged <!--sc-n-->20<!--/sc-n--> test applicants by hand, then let the AI try. We agreed on <!--sc-ok-->12<!--/sc-ok-->, the green blocks. Rejecting everyone would have matched me on <!--sc-base-->11<!--/sc-base-->, so I published that number too. The next version scores role fit.

`Gemini API` `Apps Script` `Google Sheets` `Prompt design`

**[See the code and the full results](https://github.com/harshbadhann2/ai-screening-workflow)**

<br>

## PayLedger

<a href="https://github.com/harshbadhann2/payledger"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/payledger-dark.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/payledger-light.webp" width="100%" alt="Payment requests rush one gate. Paid ones turn green, refused ones turn pink, and the wallet balance drains."></picture></a>

**A payments API that stays correct when 100 requests hit the same wallet at once.** The wallet holds <!--pl-top-->10,000<!--/pl-top--> paise and every request wants <!--pl-each-->150<!--/pl-each-->. Exactly <!--pl-ok-->66<!--/pl-ok--> go through, <!--pl-no-->34<!--/pl-no--> are refused, and <!--pl-left-->100<!--/pl-left--> paise are left, on every run. PostgreSQL row locks set the order, and the balance is always added up from a double-entry ledger, never stored.

`Java 17` `Spring Boot` `PostgreSQL` `Flyway` `Testcontainers`

**[See the code and its <!--pl-tests-->42<!--/pl-tests--> integration tests](https://github.com/harshbadhann2/payledger)**

<br>

## LeetCode

<a href="https://leetcode.com/u/harshbadhann/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/main/assets/leetcode-dark.svg"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/main/assets/leetcode-light.svg" width="100%" alt="LeetCode problems solved by topic as 3D towers, with difficulty split, longest streak and active days."></picture></a>

My count so far: <!--live-->**263** solved (116 easy, 137 medium, 10 hard) · longest streak **94 days** · 205 active days · checked daily, last change 2026-12-23<!--/live-->

<br>

## The tools I build with

<a href="https://github.com/harshbadhann2?tab=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/keys-dark.webp"><img src="https://raw.githubusercontent.com/harshbadhann2/harshbadhann2/media/keys-light.webp" width="100%" alt="A 3D keyboard. Python, Java, JavaScript, TypeScript, SQL, HTML, CSS, React, Next.js, Tailwind, Vite, Node.js, Express, Spring Boot, FastAPI, Flask, PostgreSQL, Flyway, scikit-learn, SHAP, pandas, OpenCV, NLTK, Gemini, Docker, C++, Testcontainers and Git."></picture></a>

Every key is used in at least one of my public repos. The space bar is C++, because that is what I solve LeetCode in.

<br>

## More to explore

- **[Zoom Clone](https://github.com/harshbadhann2/Zoom-Clone):** video meetings with WebRTC, chat and scheduling, on Next.js and FastAPI. [Try the live demo](https://harsh-zoom-clone.vercel.app)
- **[Superstore Sales Analysis](https://github.com/harshbadhann2/superstore-sales-analysis):** 9,994 order lines in PostgreSQL, tracing lost profit to heavy discounts, plus a sales forecast
- **[Face Recognition Attendance](https://github.com/harshbadhann2/FACE-RECOGNIZATION-ATTENDANCE-SYSTEM):** marks attendance from a live camera with OpenCV

<!--showcase-->
<!--/showcase-->

<details>
<summary><b>How this page is made</b></summary>
<br>

There are no templates or third-party widgets here. Every scene is a Python script that moves one mesh of rounded blocks and renders it in Blender. The LeetCode chart is a 3D projection written straight into SVG, and a GitHub Action redraws it every day. The same Action reads my project repos and renders a scene again when its results change.

The scripts and the data are in [`studio`](https://github.com/harshbadhann2/harshbadhann2/tree/main/studio).

</details>

<br>

**Building something in AI, payments or developer tools? I'd like to hear about it.**

[LinkedIn](https://www.linkedin.com/in/harshbadhann) · [LeetCode](https://leetcode.com/u/harshbadhann/) · [Portfolio](https://portfoliobadhann.vercel.app/) · [hbadhan050@gmail.com](mailto:hbadhan050@gmail.com)
