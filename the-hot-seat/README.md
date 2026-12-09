# 🔥 The Hot Seat

**Play it here: https://anilkumaroleti.github.io/Explainers/the-hot-seat/**

A deck of big, arguable questions about life and work as AI gets good. Each answered card makes a clear call. No "it depends" without saying what it depends on.

On the page you pick a card, write your own call first, then flip it to see the take. Open cards are an invitation to argue.

**2 of 18 takes in.**

| # | | Question | Spice | The take |
|---|---|---|---|---|
| 1 | 🧠 | [With LLMs getting smarter every month, what kind of person benefits the most compared with 3–4 years ago?](takes/01-who-wins-the-ai-era.md) | 🌶️🌶️🌶️🌶️ | 🔥 **The curious person with good taste who was always held back by execution.** |
| 2 | 🧠 | [If an AI can answer any question in seconds, what does it now mean to be "smart"?](takes/02-what-is-smart-now.md) | 🌶️🌶️🌶️ | _open_ |
| 3 | 🧠 | [Do LLMs widen or narrow the gap between the top 10% and the median person?](takes/03-gap-widen-or-narrow.md) | 🌶️🌶️🌶️🌶️ | _open_ |
| 4 | 🧠 | [Will introverts or extroverts benefit more from AI?](takes/04-introverts-or-extroverts.md) | 🌶️🌶️🌶️ | _open_ |
| 5 | 🧠 | [Which personality type is most likely to quietly lose out in the AI era, and not notice until it's too late?](takes/05-who-quietly-loses.md) | 🌶️🌶️🌶️🌶️🌶️ | _open_ |
| 6 | 💼 | [If junior work gets automated, where do future seniors come from?](takes/06-where-seniors-come-from.md) | 🌶️🌶️🌶️🌶️ | _open_ |
| 7 | 💼 | [Which job will turn out to be surprisingly AI-proof, for reasons nobody is talking about yet?](takes/07-surprisingly-ai-proof-jobs.md) | 🌶️🌶️🌶️ | _open_ |
| 8 | 💼 | [Will "manager" become everyone's job?](takes/08-everyone-a-manager.md) | 🌶️🌶️🌶️ | _open_ |
| 9 | 💼 | [When producing something costs nothing, what becomes the new proof of effort or care?](takes/09-new-proof-of-effort.md) | 🌶️🌶️🌶️🌶️ | _open_ |
| 10 | 📚 | [Should kids still learn to write essays if they'll never need to write one unaided?](takes/10-should-kids-write-essays.md) | 🌶️🌶️🌶️🌶️ | _open_ |
| 11 | 📚 | [Does constantly asking an LLM make you sharper or duller?](takes/11-sharper-or-duller.md) | 🌶️🌶️🌶️🌶️ | 🔥 **Both, often on the same day. It depends on whether you think before you ask, and after you get the answer.** |
| 12 | 📚 | [What's the modern equivalent of "knowing how to use a library"?](takes/12-the-new-library-skill.md) | 🌶️🌶️ | _open_ |
| 13 | 🌍 | [If expertise becomes cheap, does trust become the scarcest thing?](takes/13-is-trust-the-new-scarcity.md) | 🌶️🌶️🌶️🌶️ | _open_ |
| 14 | 🌍 | [Will originality matter more or less when everyone has access to the same, very good average?](takes/14-does-originality-still-matter.md) | 🌶️🌶️🌶️🌶️ | _open_ |
| 15 | 🌍 | [Which human activities will become more valuable precisely because an AI could do them?](takes/15-valuable-because-ai-could.md) | 🌶️🌶️🌶️ | _open_ |
| 16 | 🌍 | [In 10 years, what will we find embarrassing about how we used AI in 2026?](takes/16-embarrassing-in-2036.md) | 🌶️🌶️🌶️🌶️🌶️ | _open_ |
| 17 | 🪞 | [What's something you always wanted to do but couldn't execute, which is now within reach?](takes/17-now-within-reach.md) | 🌶️ | _open_ |
| 18 | 🪞 | [If you had a tireless, brilliant intern for life, what would you give them on day one?](takes/18-day-one-for-your-intern.md) | 🌶️🌶️ | _open_ |

## Add a question or a take

1. Add or edit a file in `takes/`, named `NN-short-name.md`. Start it with the front matter fields listed at the top of [`tools/hot_seat.py`](../tools/hot_seat.py). To answer an open question, set `status: answered`, add a `verdict:` line and write the take under the front matter.
2. From the repository root, run `python3 tools/hot_seat.py && python3 tools/build.py saved`.
3. Publish: `git push origin main main:gh-pages`.

This README is rewritten by `tools/hot_seat.py`, so edit the question files rather than this list.
