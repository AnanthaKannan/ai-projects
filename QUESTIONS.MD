# Model Settings and Tokens

## Temperature

Temperature controls how much variation a model uses when generating a response.

The model generates text one token at a time. At each step, it considers possible
next tokens and their likelihoods. Temperature affects how those likelihoods
influence the choice:

- **Low (0.0–0.3):** Responses tend to be more predictable and consistent.
- **Medium (around 0.5–0.8):** A balance between predictable and varied responses.
- **High (1.0 and above):** Responses tend to be more varied and surprising, but
  may also be less focused.

These are general guidelines, not guarantees. Results also depend on the model,
the prompt, and other generation settings.

| Task | Suggested temperature |
| --- | ---: |
| Data extraction, classification, code, or factual answers | 0.0–0.2 |
| General conversation or explanations | 0.5–0.8 |
| Brainstorming, stories, or taglines | 1.0 or higher |

### Try it yourself

In your script, ask: `Give me a name for a coffee shop`.

1. Set the temperature to `0` and run the prompt a few times.
2. Set it to `1.5` and run the prompt again.

The first set of names may be more similar, while the second may be more varied.
The results are not guaranteed to be identical or different on every run.

Temperature does not change what the model knows or make it more truthful. A
lower temperature generally makes its choices more consistent, not more accurate.

Gemini models commonly support temperature values from `0` to `2`, but supported
settings can vary by model and provider. Check the documentation for the model
you are using.

## Tokens

A token is a piece of text that a model processes when reading a prompt or
generating a response. A token can be a whole word, part of a word, punctuation,
or another text unit. The exact tokenization depends on the model.

These simplified examples illustrate how text might be split:

| Text | Possible tokens | Count |
| --- | --- | ---: |
| `Hello world` | `Hello`, ` world` | 2 |
| `unbelievable` | `un`, `believ`, `able` | 3 |
| `I love AI!` | `I`, ` love`, ` AI`, `!` | 4 |

These splits are illustrative; a model's tokenizer may split the same text
differently. Token counts can therefore differ between models, including Gemini
and Claude.

### Rules of thumb for English

- One token is roughly four characters, or about three-quarters of a word.
- 100 tokens is roughly 75 words.
- A page of text may contain around 500–700 tokens, depending on its length and
  formatting.
- Common words are often a single token. Uncommon words, names, code, and numbers
  may use more.
- Text in languages such as Tamil, Hindi, or Telugu may use more tokens per word
  than English. The exact count depends on the text and tokenizer.
