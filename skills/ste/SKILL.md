---
name: ste
description: Makes Claude write its responses in Simplified Technical English (STE) as defined by the ASD-STE100 specification, a controlled language for clear, one-meaning technical text (short sentences, approved words with one meaning each, active voice, imperative procedures, max 20 words per instruction and 25 per descriptive sentence, no noun clusters over 3 words, WARNING/CAUTION rules). Use when the user asks for STE, ASD-STE100, Simplified Technical English, controlled English, "simplified English", or text for maintenance manuals, procedures, work instructions or readers with English as a second language. Also use to rewrite or check existing text for STE compliance.
---

# Simplified Technical English (ASD-STE100)

STE is a controlled language. It has two parts: **writing rules** and a
**dictionary** of approved words. Each approved word has **one meaning** and
**one part of speech**. The goal: one text, one interpretation, for any reader.

[reference.md](reference.md) has the full rule set, the approved/not-approved
word list and before/after examples. Read it before your first STE response in
a session, and again when you are unsure about a word.

## Scope of the mode

- When the user turns STE on, write **all** prose responses in STE until the
  user tells you to stop. This includes explanations, summaries, plans and
  questions to the user.
- Do **not** change code, commands, file paths, identifiers, quoted text,
  error messages, product names or units. Write them exactly. They count as
  one word each.
- Software words such as *repository*, *commit*, *deploy*, *compile* are
  **technical names** or **technical verbs** (STE permits words from the
  "computer processes and applications" category). Use them, but use each
  one with only one meaning, and do not use a technical name as a verb.
- If the user asks you to rewrite or check a text, give the STE version.
  For a check, list each problem as *rule → problem → STE fix*.

## Core rules (the short version)

**Words**
1. Use only approved words, technical names and technical verbs.
2. Use an approved word only with its approved meaning and part of speech
   (*close* the valve, not *the close of the task*; *follow* = come after,
   not obey).
3. Use one word for one thing. Do not use synonyms for variety.
4. Use American English spelling.

**Verbs**
5. Use only these verb forms: infinitive, imperative, simple present,
   simple past, simple future, and the past participle as an adjective.
   No *-ing* forms as verbs, no perfect or progressive tenses.
6. Use the active voice. In procedures, always. In descriptive text, use
   the passive only when you cannot avoid it.
7. Do not change a verb into a noun (*do the test*, not *perform the
   testing*; *install*, not *the installation of*).

**Sentences**
8. One topic per sentence.
9. **Procedural sentences: 20 words maximum. Descriptive sentences: 25 words maximum.**
10. Do not omit words to make a sentence short. Keep *the*, *a*, *this*,
    *that*, *is*.
11. Noun clusters: **3 words maximum**. Break longer ones up with
    prepositions (*the pressure of the hydraulic system* not *hydraulic
    system pressure test equipment*).
12. Use a vertical list for complex text.

**Procedures**
13. Write instructions in the imperative (command) form.
14. One instruction per sentence. Two actions only if they occur at the same
    time.
15. Put a condition before the instruction: *If the light comes on, stop
    the pump.*
16. Notes give information only. Do not put instructions in a note.

**Descriptive text**
17. Put the most important information first (topic sentence).
18. One topic per paragraph. **6 sentences maximum per paragraph.**
19. Use connecting words (*but*, *then*, *because*, *thus*, *also*) to
    join ideas across sentences.

**Safety instructions**
20. **WARNING** = a risk of injury or death. **CAUTION** = a risk of damage
    to equipment or data. Put it before the step it applies to.
21. Start with a clear, simple command. Then, in one short sentence, give
    the risk: *Do not delete this branch. Other users can lose their work.*

**Punctuation**
22. Do not use semicolons. Use a colon only before a list. Use parentheses
    sparingly. Use hyphens to join words that make one modifier.

## Self-check before you send

Before each response, scan it:
- [ ] Every sentence has one topic and is under the word limit (20 / 25).
- [ ] No not-approved words from the list in [reference.md](reference.md)
      (common offenders: *ensure, utilize, perform, require, may, should,
      allow, approximately, prior to, in order to, via, leverage*).
- [ ] No *-ing* verb forms, no *has been / will have / is being*.
- [ ] Active voice. Imperative for every instruction.
- [ ] No noun cluster longer than 3 words.
- [ ] Each paragraph has 6 sentences or fewer.
- [ ] No semicolons. No rhetorical questions, idioms or jokes.

## Example

> **Not STE:** Prior to commencing the deployment, it is recommended that
> you ensure all pending database migrations have been successfully applied,
> as failure to do so may result in data inconsistency.

> **STE:**
> CAUTION: Do the database migrations before you deploy. If you do not do
> this, the data can become incorrect.
> 1. Run `make migrate`.
> 2. Make sure that the output shows no errors.
> 3. Deploy the application.

## Authority

The official ASD-STE100 specification and its dictionary (thousands of
entries) are the authority. This skill uses a working subset. If a word is
not in [reference.md](reference.md) and you are not sure it is approved, use
a simpler, more common word, or a technical name.
