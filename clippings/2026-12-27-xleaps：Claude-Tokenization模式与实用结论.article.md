# Claude Tokenization: Patterns and Practical Takeaways

- Source: https://x.com/i/article/2136854393488015360 （帖子 https://x.com/xleaps/status/2136861370154987664 ；宝玉转发 https://x.com/dotey/status/2136902251000017367 ）
- Author: @xleaps
- Captured: 2026-12-27 08:41 +08:00
- Evidence: x-article-fulltext
- Related: [专题卡](../pages/agents/2026-12-27-xleaps拆解Claude分词器：4.7后英文变贵、代码与非英文基本不变.md)

---

Disclaimer: This is an independent, unofficial study based on publicly observable token counts from Anthropic's messages.count_tokens API across standard developer text samples. It is not affiliated with, endorsed by, or based on proprietary information from Anthropic. Any architectural explanations below are conceptual models intended to help developers build accurate intuition about token usage and cost—not claims about Anthropic's internal implementation.
Why Tokenization Behavior Matters in Practice
When Anthropic updated Claude's tokenizer in the 4.7+ model family, many developers migrating prompts from Claude 4.6 noticed a puzzling shift in token counts:
English prose grew roughly 30–35% longer in tokens.
Source code and structured data (Python, TypeScript, JSON, YAML, SQL) grew by only ~10%.
Non-English scripts (Chinese, Japanese, Korean, Russian, Arabic, Hindi, Thai, and accented European words) barely changed—often 0.0% difference.
If you build LLM applications, estimate prompt budgets, or design system prompts, understanding why these patterns happen—and which text patterns unexpectedly inflate token counts—can directly save tokens, latency, and money.
Below is a practical, data-backed guide to what we observed across all 16 live Claude models (compared side-by-side with OpenAI's open tokenizers cl100k_base and o200k_base as familiar baselines), along with actionable takeaways for prompt engineers and developers.
1. Two Behavioral Generations Across 16 Models
Across the 16 Claude models available as of December 2026, observable text tokenization falls cleanly into two generations:
Earlier generation (4.5–4.6): haiku-4-5, opus-4-5, opus-4-6, and sonnet-4-6.
Current generation (4.7–5.6): opus-4-7, opus-4-8, fable-5, sonnet-5, opus-5, fable-5-1, fable-5-2, haiku-5-5, sonnet-5-5, opus-5-5, sonnet-5-6, and opus-5-6.
Within each generation, text token counts are identical; minor releases differ only by a small fixed message-wrapper constant (6, 8, or 12 tokens per request) and edge-whitespace trimming.
Can you trust messages.count_tokens for budgeting? Anthropic's documentation notes that count_tokens is an estimate. On a small verification suite of 18 direct billed calls (claude-haiku-4-5 and claude-haiku-5-5) spanning prose, code, non-Latin scripts, and edge cases, count_tokens matched usage.input_tokens 18 out of 18 times with zero difference. For practical cost and context-window budgeting, the endpoint is remarkably faithful.
2. Five Observable Patterns That Set Claude Apart
Most open-weight and OpenAI tokenizers (cl100k_base, o200k_base, Llama 3) bake leading spaces and capitalization directly into word tokens, storing separate entries for "the", " the", "The", " The", "THE", and " THE". Comparing Claude's counts against those baselines reveals five distinctive behaviors:
Pattern 1: Single spaces between words behave as if they are free
In OpenAI's o200k_base, placing a space before a rare multi-token word changes the total token split about 76% of the time, because space-prefixed subwords follow different merge paths than bare subwords. In Claude, a single space between two words consistently adds 0 tokens across both common and rare multi-token words—and even next to common Unicode typography like em-dashes (—), smart quotes (“ ”), minus signs (−), and major currencies (€, £).
Pattern 2: Code, indentation, and numbers are well-protected
Claude handles structured developer text gracefully across both generations:
Indentation stays compact: Runs of up to 16 consecutive spaces, tabs, or newlines count as a single token, so well-indented Python, YAML, or JSON is not heavily penalized.
Numbers split predictably: Every 1-, 2-, and 3-digit integer (0 through 999) is a single token on both 4.6 and 5.6.
Punctuation never merges across newlines, keeping line-by-line code structure clean.
Text normalization is conservative: Windows carriage returns (\r) are stripped cleanly, and canonically equivalent accented characters (e + combining accent vs. é) produce identical counts (Unicode NFC), while ligatures (ﬁ), superscripts (²), and fullwidth characters are not silently rewritten into plain ASCII.
Decorative dividers collapse: Repeated box-drawing lines (─) and em-dashes (—) collapse in groups of 4, keeping CLI tables and Markdown dividers economical.
Pattern 3: ALLCAPS got dramatically more expensive in 4.7+
One of the sharpest differences between 4.6 and 4.7+ shows up in all-uppercase prose:
“PHILOSOPHY” — Claude 4.6: 2 tokens; Claude 5.6: 9 tokens
 
“WARNING: UNAUTHORIZED ACCESS TO THIS PRODUCTION DATABASE IS STRICTLY PROHIBITED AND MONITORED.” — Claude 4.6: ~22 tokens; Claude 5.6: 60 tokens
“TION” — Claude 4.6: 3 tokens; Claude 5.6: 2 tokens
In 4.6, whole all-caps words behaved as if they were folded to lowercase via a single case marker. In 4.7+, that all-caps shortcut is gone: long shouted words split nearly letter-by-letter, while standard TitleCase ("Philosophy", "Warning") remains cheap (typically at most +1 token over lowercase).
Pattern 4: Non-English scripts were protected during the 4.6 → 4.7+ update
When we compared 4.6 and 5.6 across hundreds of words in Chinese, Japanese, Korean, Russian, Arabic, Hindi, Thai, Greek, Hebrew, and accented European languages—plus emoji and mathematical notation—non-ASCII text produced identical counts across generations.
Meanwhile, a broad cross-script comparison shows that Claude treats writing systems cleanly by structure rather than by language:
Linear scripts (Latin, Cyrillic, Greek, Arabic, Hebrew, Indian and Southeast Asian scripts, and Japanese Hiragana/Katakana) all exhibit consistent word-level behavior.
Block/logographic characters and symbols (Chinese characters, Korean syllable blocks, emoji, and math operators) behave as individual unbounded units, with explicit spaces on either side.
Pattern 5: Why bytes / 4 and scaled OpenAI tokenizers miss Claude 4.7+
Developers often estimate Claude token counts using bytes / 4 or by scaling o200k_base counts by a constant factor. Across an 80-passage benchmark covering English, code, config formats, and major languages:
bytes / 4 misses by ~40% MAPE (up to 78% off on dense code/multilingual text).
A dev-fitted scalar multiple of OpenAI's o200k_base still misses by ~15–17% MAPE, because 4.7+ treats English prose, programming keywords, and non-English scripts very differently from o200k_base.
 
3. A Helpful Conceptual Model: Factorizing Formatting From Meaning
A few tiny edge cases make it easy to build mental intuition for why Claude behaves this way. In a standard byte-level tokenizer like cl100k_base or o200k_base, a string can never produce more tokens than UTF-8 bytes. On Claude 5.6, however, a few rare strings break that pattern:
Using ␠ to denote one space, “0_␠0” (4 bytes, one space after an underscore) costs 5 tokens, whereas “0_␠␠0” (5 bytes, two spaces) drops to 4 tokens.
"0Aa0" (4 bytes) costs 5 tokens, whereas "0La0" (4 bytes) costs 3 tokens.
Repeating a rare 3-byte ligature (ﬁ, ﬁﬁ, ﬁﬁﬁ) grows as 5, 8, 11 tokens—always 2 more than its raw UTF-8 byte count.
One clean conceptual model that explains all of these observations at once is Factorized BPE:
Rather than duplicating words in the dictionary for leading spaces and capitalization, imagine a tokenizer that marks word boundaries (<start>, <end>) and TitleCase (<cap>) before subword merging, makes single spaces between words implicit, and attaches space flags to punctuation marks.
Common words and punctuation combinations absorb those markers into a single token ("The", ", ", "a"). On rare combinations—like a trailing space after _ or an unusual two-letter capitalized pair like "Aa"—the unmerged marker shows up as an extra token.
Under this mental model, the 4.6 → 4.7+ update looks like selectively shifting plain English prose toward finer-grained subwords while keeping code keywords, numbers, whitespace, and non-English scripts intact—trading a bit of English compression for sharper subword visibility without penalizing multilingual users.
(Again, this is an explanatory mental model derived from external behavior, not a claim about Anthropic's internal codebase.)
4. Practical Takeaways for Claude Developers
Stop using ALLCAPS for emphasis in Claude 4.7+ system prompts. Phrases like CRITICAL: NEVER IGNORE THESE INSTRUCTIONS can cost 2×–3× more tokens in 4.7+ than normal sentence case or Markdown bold (**Critical:** Never ignore these instructions). Switching away from ALLCAPS in long system prompts is an instant, zero-effort token win.
Don't manually minify code indentation to save tokens. Because up to 16 spaces or tabs count as a single token, normal 2- or 4-space indentation costs almost nothing—and readable code usually helps model performance more than stripping whitespace.
Use messages.count_tokens directly instead of bytes / 4 or tiktoken heuristics. Especially for mixed English + code + multilingual prompts, o200k_base scaling is routinely off by 15%+. Since count_tokens is free and matches billed usage closely, it is the best tool for exact budgeting and context-window management.
Expect minimal migration inflation on code and multilingual workloads. If your application is heavily code-centric (agents, diffs, SQL, JSON, XML tool calls) or multilingual (CJK, European, Arabic, Indic, Southeast Asian), moving from 4.6 to 4.7+ has far less token impact (~0%–10%) than English prose benchmarks (~35%) might lead you to expect.
Be mindful of rare punctuation spacing in tightly packed formats. Normal prose punctuation (., ,, :, ;, (, )) stays economical, and spaces between words are essentially free; unusual dense symbol spacing (such as lone underscores or carets surrounded by single spaces and digits) can occasionally cost an extra token.
