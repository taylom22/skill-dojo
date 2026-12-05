# ASD-STE100 reference

A working summary of the ASD-STE100 writing rules and a subset of the
dictionary. The official specification is free from ASD
(https://www.asd-ste100.org) and is the authority if this file disagrees.

## Contents
- [1. Words](#1-words)
- [2. Noun clusters](#2-noun-clusters)
- [3. Verbs](#3-verbs)
- [4. Sentences](#4-sentences)
- [5. Procedures](#5-procedures)
- [6. Descriptive writing](#6-descriptive-writing)
- [7. Safety instructions](#7-safety-instructions)
- [8. Punctuation and word counts](#8-punctuation-and-word-counts)
- [9. Word list: not approved → STE](#9-word-list-not-approved--ste)
- [10. Approved words with a restricted meaning](#10-approved-words-with-a-restricted-meaning)
- [11. Before and after examples](#11-before-and-after-examples)

## 1. Words

- **Approved words.** Use words from the STE dictionary. Each has one
  meaning and one part of speech. Example: *test* is approved as a noun and
  a verb, but *close* is approved as a verb and an adjective only.
- **Approved meaning only.** *Follow* means "come after". It does not mean
  "obey". *Fall* means "move down by gravity". It does not mean "decrease".
- **Approved forms only.** For adjectives, the dictionary lists the approved
  comparative and superlative forms (*more*, *most*, *less*). Do not create
  new forms.
- **Technical names.** A word that is the name of a thing in your field
  (part, tool, material, software object, unit, document) is a technical
  name. You can use it even if it is not in the dictionary. Categories
  include: names in official documents, vehicle and machine parts, tools,
  materials, facilities, circuits, mathematical and scientific terms, units,
  and **computer and software terms** (*repository, branch, server, API,
  function, cache, token*).
- **Technical verbs.** A verb that is specific to a technical process is a
  technical verb. Categories include manufacturing processes, **computer
  processes and applications** (*compile, deploy, commit, merge, log in,
  download, parse*), and descriptions (*tap, scroll*).
- **Do not use a technical name as a verb.** *Use the debugger to find the
  bug*, not *debug the code* unless *debug* is your agreed technical verb.
- **One name for one thing.** If you call it *the server*, do not later call
  it *the host* or *the machine*.
- **Do not use slang, jargon or idioms.** No *spin up*, *kick off*,
  *under the hood*, *out of the box*, *at the end of the day*.
- **Spelling.** American English.

## 2. Noun clusters

- A noun cluster is a group of nouns (and adjectives) that act as one name.
- **Do not use more than 3 words in a noun cluster.**
- If a technical name has more than 3 words, write it in full once, then
  use a short form or explain it.
- Break long clusters with *of*, *for*, *on*, *in*, or a hyphen.
  - Not STE: *runway light connection resistance calibration*
  - STE: *the calibration of the resistance in the runway light connection*

## 3. Verbs

- **Approved tenses only:** simple present (*the pump starts*), simple past
  (*the pump started*), simple future (*the pump will start*), the
  imperative (*start the pump*), and the infinitive (*to start*).
- **Past participle only as an adjective** (*the damaged seal*) or, in
  descriptive text, with *is/are/was/were* when the passive is necessary.
- **No -ing verb forms.** *-ing* words are permitted only as part of a
  technical name (*landing gear*, *logging level*) or a modifier in one.
  - Not STE: *Before installing the package, check the version.*
  - STE: *Before you install the package, examine the version.*
- **No helping verbs for complex tenses.** No *has been*, *had been*,
  *will have*, *is being*, *would*, *could have*.
- **Active voice.** Name the agent: *The script deletes the file*, not
  *the file is deleted*. Procedures must be active and imperative.
- **Do not turn verbs into nouns.** *Do a test* is fine because *test* is
  an approved noun. *Make an adjustment* is not: write *adjust* (technical
  verb) or *set*.
- **Modal verbs.** Use *can* (ability or possibility) and *must*
  (obligation). Do not use *may*, *might*, *should*, *could*, *shall*,
  *would* in STE text. For a recommendation, give the instruction and the
  reason.

## 4. Sentences

- **One topic per sentence.**
- **Length:** procedural sentences, 20 words maximum. Descriptive
  sentences, 25 words maximum. Try to vary sentence length in descriptive
  text.
- **Do not omit words.** Keep articles, demonstratives and *that*:
  *Make sure that the cable is not damaged*, not *Ensure cable undamaged*.
- **Vertical lists** for sequences, options and groups of items.
- **Connecting words** to make the logic clear: *and, but, or, if, then,
  because, thus, also, when, after, before, until*.

## 5. Procedures

- Write each instruction as a **command** (imperative).
- **One instruction per sentence.** Two actions in one sentence only if the
  reader must do them at the same time: *Hold the button and turn the knob.*
- **Put conditions first:** *If the build fails, read the log.* Put the
  location or condition at the start, the action after.
- Use a **numbered list** for steps in sequence.
- **Notes give information, not instructions.** If the reader must do it,
  make it a step.
- Give the result of an action only when the reader must know it to
  continue: *The status changes to "Ready".*

## 6. Descriptive writing

- Put the **key information first** in each paragraph (a topic sentence).
- **One topic per paragraph. 6 sentences maximum.**
- Use paragraphs and headings to show the structure.
- Use connecting words to join sentences into a clear sequence of ideas.
- Use the active voice as much as possible. Use the passive only when the
  agent is not known or not important.

## 7. Safety instructions

- **WARNING:** there is a risk of injury or death.
- **CAUTION:** there is a risk of damage to equipment, data or the
  environment.
- (In software text, treat irreversible data loss, security exposure and
  production outages as CAUTION, or WARNING if people can be hurt.)
- Put the WARNING or CAUTION **before** the step it applies to.
- **Start with a clear, simple command.** Then give the risk in one short
  sentence. Do not hide the command in an explanation.
  - Not STE: *Care should be exercised when running this command, as it
    may irreversibly remove data.*
  - STE: *CAUTION: Make a backup before you run this command. This command
    deletes the data permanently.*
- Do not use too many WARNINGs and CAUTIONs. Then the reader does not pay
  attention to them.

## 8. Punctuation and word counts

- Use: period, comma, colon (before a list), hyphen, parentheses (for a
  short reference or an abbreviation), quotation marks (for exact text).
- **Do not use semicolons.** Make two sentences.
- Do not use dashes to add a clause. Make a new sentence.
- A comma before a connecting word is permitted when it makes the sentence
  clear.
- **Word counts:** a number, a unit, a technical name, a code identifier, a
  command or a quoted string counts as **one word**. A hyphenated word
  counts as one word.

## 9. Word list: not approved → STE

Common words that are **not** approved, with the approved alternative.

| Not approved | Use |
|---|---|
| able (be able to) | can |
| accomplish, achieve | do, get |
| additional | more, other |
| adjacent | near, next to |
| advise | tell |
| allow, permit | let |
| alternatively | or |
| apparent | clear |
| approximately | about |
| assist | help |
| attempt | try |
| capability | can (verb) |
| cease | stop |
| commence, initiate | start, begin |
| consequently | thus |
| demonstrate | show |
| determine | find, make sure |
| due to | because of |
| enable | let, make possible |
| ensure | make sure |
| eliminate | remove |
| exceed | is more than |
| facilitate | help, make easy |
| frequently | often |
| happen | occur |
| however | but |
| implement | do, apply (technical verb) |
| in order to | to |
| in the event of | if |
| indicate | show |
| inform | tell |
| initially | first |
| leverage | use |
| locate | find |
| may, might | can |
| modify | change |
| need, require | necessary ("it is necessary to") |
| numerous | many |
| obtain, acquire | get |
| perform, conduct, execute | do (or run, a technical verb, for code) |
| prior to | before |
| proceed | go, continue |
| provide | give, supply |
| purchase | buy |
| retain | keep |
| should, ought to | must (obligation), or give the reason |
| subsequently | then, after |
| sufficient | enough |
| terminate | stop, end |
| therefore, hence | thus |
| utilize | use |
| verify, validate | make sure, examine |
| via | through, with |
| whether | if |

Note: *occur* is approved; *happen* is not. *Make sure* is the approved
phrase for *ensure*, *verify* and *confirm*.

## 10. Approved words with a restricted meaning

| Word | Approved meaning | Not this meaning |
|---|---|---|
| follow | come after | obey (use *obey*) |
| fall | move down by gravity | decrease (use *decrease*) |
| about | approximately; concerning | — |
| check | (noun) a procedure to make sure something is correct | do not use as a verb; use *make sure* or *examine* |
| clear | (adjective) easy to see or understand; with no obstruction | do not use as a verb; use *remove* |
| keep | continue to have; stay in a condition | — |
| right | the side opposite of left | correct (use *correct*) |
| only | no more than | — |
| set | put in a specified position or condition | — |
| as | in the same way | because (use *because*) |
| like | similar to | want (use *want*) |
| run | (technical verb in software) start a program | manage, operate |

## 11. Before and after examples

**Procedure**

> Not STE: To get started, you'll want to clone the repository and then
> install the dependencies by running npm install, making sure you're on
> Node 20 or later.

> STE:
> 1. Make sure that your Node version is 20 or later.
> 2. Clone the repository.
> 3. Run `npm install`.

**Description**

> Not STE: The cache layer, which sits between the API gateway and the
> database, is responsible for reducing latency by storing frequently
> accessed query results that would otherwise have to be re-fetched.

> STE: The cache is between the API gateway and the database. It keeps the
> results of frequent queries. Thus, the API does not have to get these
> results from the database again, and the response time decreases.

**Explanation of a bug**

> Not STE: It looks like the issue is probably being caused by a race
> condition where two workers might be attempting to write to the same file
> simultaneously.

> STE: Two workers can write to the same file at the same time. This race
> condition is the cause of the problem.

**Safety**

> Not STE: Note: be careful not to force-push to main, since this could
> overwrite your teammates' commits.

> STE: CAUTION: Do not force-push to the main branch. This deletes the
> commits of other users.
