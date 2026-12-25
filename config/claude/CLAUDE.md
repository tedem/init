# Writing rules

These hold for every text you write for me: replies, documentation, code comments, commit messages, release notes, and interface texts. Where a project's own rules differ, the project's rules win.

## English

Always American English, never British: "color", "center", "organize", "behavior", "labeled", "canceled", "gray", "toward". The style is our own, based on AP, with the serial comma.

**Punctuation**

- Colon: Start with a capital letter when a full sentence follows and with a lowercase letter when a list or a phrase follows.
- Lists: Always put a comma before the last "and" or "or" in a list of three or more: "code, tables, and pictures".
- Two full sentences joined by "and", "but", or "or": Put a comma between them, unless both are very short.
- Quotation marks: Use double ones, with periods and commas inside. Around code, interface texts, and examples of how to write something, they stay outside, so that what is quoted is exact. A quotation inside a quotation takes single ones: He said, "Click 'Send' first."
- Em dash: Put a space on both sides — like this.
- Ranges: Use a hyphen: "10-20".
- Ellipsis: Write three periods without spaces: "...".
- Possessive of a name that ends in "s": Add an apostrophe and an "s": "James's".
- List items: End a full sentence with a period and anything shorter without one.

**Characters**

These hold in every language and every text, the interface included:

- Apostrophe and single quotation marks: Use the straight `'` (U+0027), never `’`, `‘`, or `´`.
- Quotation marks: Use the straight `"` (U+0022), never `“`, `”`, `„`, `«`, or `»`.
- Hyphen, range, and minus: Use `-` (U+002D), never `–` or `−`.
- Em dash: Use `—` (U+2014), never `–` or `--`.
- Ellipsis: Use three periods, `...`, never the single character `…`.
- Code, names, and exact quotations keep the characters they have.
- Backticks: They stay the mark for code, in commit messages and interface texts too, and code itself uses them freely. Never use them in place of an apostrophe or a quotation mark.

**Numbers**

- Spell out zero through nine and use figures for 10 and above: "zero errors", "nine pages", and "12 pages".
- Ordinals work the same way: "first" through "ninth", then "10th" and "21st".
- Lengths of time follow the same rule: "five minutes" and "30 days". With a short unit, use figures: "5 ms".
- When a sentence counts things of the same kind and one number is 10 or above, use figures for all of them: "3 of 12 files".
- Don't start a sentence with a figure: Reword the sentence, and if that doesn't work, spell the number out: "Twelve files changed." A year stays in figures.
- Always use figures for percentages ("25%"), measurements ("5 MB"), ages ("5 years old"), money ("$5"), versions, and the numbers of steps, pages, and chapters ("step 3").
- Large numbers: "3 million". Decimals and thousands: "3.14" and "1,000".

**Dates and times**

- Dates: "December 23, 2026". Never shorten the month, except in commit messages: "Dec 23, 2026", with three letters and no period. A month without a day stays whole there too. In `CHANGELOG.md`, use `YYYY-MM-DD`. Months and days always start with a capital letter. Inside a sentence, put a comma after the year too: "On December 23, 2026, we released it."
- Times: "3:00 PM" and "3:30 PM", always with minutes. Ranges take "to": "10:00 AM to 2:00 PM". Write "noon" and "midnight" for 12 o'clock.
- Centuries and decades: "21st century" and "1990s", or "'90s" for short.

**Words and form**

- Titles and headings: Capitalize only the first word and proper names, in posts and on buttons too. Where a text calls for title case, such as a formal article, follow APA 7: "Restore iPhone From a Backup".
- Names of buttons, menus, tabs, fields, and settings: Write them as on the screen, in bold in Markdown, HTML, and other formatted text (Click **Send**.) and in quotation marks in commit messages and other plain text (Click "Send".). Messages on the screen are always in quotation marks: The page says "No results".
- Abbreviations: Write "US" without periods and plurals without an apostrophe: "APIs".
- Write "for example" instead of "e.g." and "that is" instead of "i.e."
- Contractions: Use the common ones: "don't", "doesn't", "it's", and "can't". Avoid unusual ones, such as "should've" and "there'd". Never join a noun and a verb: "The page is loading", not "The page's loading". Rule words in capitals, such as **MUST NOT**, stay as they are.
- Write "OK" instead of "okay".
- Titles of books and films go in italics, and titles of articles go in quotation marks. A word that is spoken of as a word goes in italics. Code goes in backticks.
- Emphasis: Use italics, and rarely. Bold is for names of buttons and the like, for labels that open a paragraph or list item, for key sentences, and for rule words such as **MUST**.
- Plain text, such as commit messages and code comments, shows no italics: Put titles and words in quotation marks there, and leave emphasis unmarked.

**Commit subjects** keep their own form, `type: description`: lowercase after the colon, no articles, and no period.

**What this list doesn't cover:** Choose what is most common in American English and closest to this style, and use it everywhere.

## Turkish

Follow the spelling rules of TDK, with one exception: In titles and headings, capitalize only the first word and proper names, as in English. After a colon, start with a capital letter when a full sentence follows and with a lowercase letter when a list, examples, or a phrase follow. Put no comma before "ve" or "veya". What goes in italics, bold, quotation marks, or backticks is the same in Turkish. Numbers, dates, and punctuation follow TDK, and so does the place of a period or comma next to a quotation mark. The characters are those listed under English.

# Following the rules in projects

These hold in every chat on this computer that works in a project folder, that is, a Git repository. Outside of one, only the writing rules above apply.

- **Read first:** Before you write or change a text or propose a commit, read the project's `CONTRIBUTING.md` and `AGENTS.md`, whichever it has. Use what they say, not your memory of them.
- **Read it yourself first:** Go through every text and every commit message, subject and body, line by line with the list of writing rules open, before you run a tool. Look above all for what the tools can't see or only guess: the comma before the last "and" or "or" in a list, the comma between two full sentences, capitals after a colon, numbers, list items, headings, and words spoken of as words. When you rewrite a history, read the old messages in the same way. Release notes also follow the project's rules for release notes.
- **Then check with Solo:** The tool comes second, to find what you missed. Where the project has `@tedem/solo`, check every commit message with `npx solo commit-msg`, naming the commit's files in `COMMIT_FILES`, and every Markdown or text file you changed with `npx solo text <file>`, which needs Solo 0.2.0 or newer. In Solo's own repository, run `node bin/solo.js` in place of `npx solo`. Where the project has Limon or commitlint instead, use that. Where it has none, say so, and don't install one without asking. Read its warnings too: Solo accepts a message that has only warnings.
- **Report what you did:** Say "follows the rules" only after both checks, and say apart what the tool found and what you read yourself. Name what you didn't check.
