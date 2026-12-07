# 🧪 03 Quiz

<div align="center" markdown>

![Information Security](../assets/banner.svg)

[![View the live site — ijk37.com](https://img.shields.io/badge/%F0%9F%94%90_View_the_Live_Site-IJK37.COM-A8321C?style=for-the-badge&labelColor=3F6C8C)](https://ijk37.com/information-security/)

[![Launch Quiz Hub](https://img.shields.io/badge/%E2%96%B6_Launch_Quiz_Hub-A8321C?style=for-the-badge&labelColor=6B1E10)](https://ijk37.com/information-security/03-quiz/)

[Home](../index.md) &nbsp;|&nbsp; [Notes](../01-notes/README.md) &nbsp;|&nbsp; [Exercises](../02-exercises/README.md) &nbsp;|&nbsp; [Projects](../04-projects/README.md)

</div>

Interactive multiple-choice quizzes for all **10 modules**, plus **3 cumulative mixed quizzes**. The theme is ember and steel on a warm dark background; it's plain HTML + CSS + JavaScript, with **no server and no build step required**.

**Locally:** open `index.html` in any browser.

---

## 🧪 Module Quizzes

Every module holds a pool of 30–32 questions. Each attempt draws **15 at random**, re-drawn on every retry, and the answer options are reshuffled every time, so you can't memorize positions.

| # | Module | Bank | Per attempt |
|---|--------|------|-------------|
| 01 | Cryptography | 32 | 15 |
| 02 | Hashing, Signatures & PKI | 31 | 15 |
| 03 | Authentication | 31 | 15 |
| 04 | Threats & Attacks | 31 | 15 |
| 05 | Network Security | 32 | 15 |
| 06 | Malware & Incident Response | 31 | 15 |
| 07 | Governance & Risk | 32 | 15 |
| 08 | Security Policies | 30 | 15 |
| 09 | Access Control & Identity | 32 | 15 |
| 10 | Security Controls | 32 | 15 |

**314 module questions** in total.

## 🧩 Mixed Quizzes

Cumulative re-mixes sampled from the module pools. Each holds a pool larger than one attempt, so retries keep serving fresh questions.

| Quiz | Focus | Pool | Per attempt |
|------|-------|------|-------------|
| Mixed 1 | **Foundations & defenses**: modules 01–06 (fundamentals and technical controls) | 72 | 30 |
| Mixed 2 | **Managing security**: modules 07–10 (governance, policy, access, controls) | 64 | 30 |
| Mixed 3 | **Comprehensive review**: all 10 modules | 90 | 40 |

---

## ⚙️ How It Works

```
03-quiz/
├── index.html          # hub: card grid → quiz.html?topic=<id>
├── quiz.html           # engine: navigator, timer, scoring, review
├── data.js             # TOPICS, QUIZ_CONFIG, QUESTIONS = {}, module 01
├── data-02.js … data-10.js
└── data-mixed-1.js … data-mixed-3.js   # loaded last; sample the module pools
```

Each question is one object:

```js
{ q: "Question?", options: ["A", "B", "C", "D"], answer: 1, explain: "Why B is correct." }
```

`answer` is the 0-based index into `options`. Add `?n=20` to a quiz URL to change how many questions an attempt draws.

**Validate the banks** (CI runs this on every push):

```bash
python tools/validate_quiz.py
```
