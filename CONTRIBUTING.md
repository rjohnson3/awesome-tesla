# Contributing to Awesome Tesla

Thank you for helping maintain a useful, independent directory of resources for Tesla vehicles, owners and developers.

## Submit a resource

1. Search [the directory](README.md), [legacy resources](LEGACY.md) and [open pull requests](https://github.com/rjohnson3/awesome-tesla/pulls) to avoid duplicates.
2. Use the [new resource issue form](https://github.com/rjohnson3/awesome-tesla/issues/new/choose), or fork and add one entry to the canonical [data/resources.json](data/resources.json). Copy the structure of a similar entry. Leave unknown facts explicit instead of guessing.
3. Supply primary source URLs for pricing, credentials and scopes, privacy and compatibility. Explain what you personally tested (if anything) and disclose your affiliation. Do not grant broad Tesla access merely to verify a resource.
4. Run `python3 scripts/build.py` and `python3 scripts/build.py --check`, then include the generated files in your PR. Do not manually edit generated README or site HTML. Python 3.10+; no packages required.
5. Submit a pull request with the checklist.

Example (abbreviated; copy an existing entry for all required fields):

```json
{
  "id": "example-resource",
  "name": "Example resource",
  "url": "https://example.com/",
  "category": "charging",
  "description": "Explain what the resource does factually.",
  "platforms": ["Web"],
  "pricing": "Unknown",
  "access": "Unknown"
}
```

Maintain the original description and contributor attribution in Git history. Review status may be set to `documentation-reviewed` only after a maintainer has checked the cited sources; otherwise use `existing-listing` without a review date. Keep `updated_on` and `added_on` accurate. See [review standards](REVIEW.md) for the complete criteria.

## Review checklist

- The resource is legitimate and specifically useful to Tesla owners, enthusiasts or developers. Give evidence of publisher identity, current functionality, compatibility, region and firmware where applicable.
- Disclose free tiers, subscriptions, API or hardware costs and important limitations; avoid marketing superlatives.
- Document Tesla, Google, Spotify or other sign-in, vehicle commands, location, virtual keys, and other requested permissions. Prefer least privilege and official Tesla authorization.
- Supply a privacy/security policy or documented data-handling behavior. Identify sensitive data and where it is processed; avoid unverifiable privacy claims.
- Use canonical URLs without affiliate, referral or tracking parameters. For software, cite source and applicable license before claiming open source.
- Never promote distracting in-motion entertainment, safety-system bypasses, unauthorized vehicle access or unsafe electrical/vehicle modifications. Browser entertainment is for safely parked use.
- Never provide account credentials, tokens, private footage, personal data, VINs or sensitive screenshots.
- Explain any relationship with the provider. A listing is not independent certification or endorsement.

## Maintenance

[Report a correction](https://github.com/rjohnson3/awesome-tesla/issues/new/choose) or submit a focused PR for changed terms, outdated compatibility, dead links and safety/privacy concerns. The weekly automated audit reports potentially broken links and stale source repositories; a maintainer reviews findings before modifying the catalog. Preserve discontinued or unverified resources in [LEGACY.md](LEGACY.md).

## Licensing

By submitting new original material, you agree to make it available under the [Creative Commons Attribution 4.0 International license](LICENSE), and confirm that you are authorized to grant it. Respect the scope and third-party exclusions in [NOTICE.md](NOTICE.md). Do not submit copyrighted material you do not have permission to license.
