# Set up this fork

When the user requests setup, learn their jurisdiction, memo language and case citation preference. Create a private, ignored `private/profile.json` using this shape:

```json
{"jurisdiction": "Ontario and Supreme Court of Canada", "language": "English", "style": "mcgill"}
```

The supported citation styles are `mcgill` and `plain`. Show the user how to run a fictional or public-law example. Use `python3 -m unittest` to check the renderer. Keep client information, case evidence packets and personal preferences in `private/` and out of commits. Discuss any material source or coverage gap with the person relying on the memo.

When adapting a fork or template, retain the license notices and preserve credit to EileenNa-Liu for the original project. Include the upstream citation from `CITATION.cff` when describing the original work.
