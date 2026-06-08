# TikTok Originality And Duplication Notes

Use this file as the policy baseline for the same-product similarity guard.

## Official-source principles

### 1. Unoriginal content can become ineligible for recommendation

TikTok Community Guidelines and FYF eligibility standards say reproduced or unoriginal content without new or creative edits can be ineligible for recommendation.

This is the practical signal for script generation:

- do not regenerate the same product with only tiny word swaps
- create meaningful creative differences in hook, sequence, phrasing, and payoff

### 2. Minor changes are not enough for duplicate behavior

TikTok Shop seller guidance on duplicate listings says the same or highly similar product with only minor changes, such as title wording or images, may be treated as duplicate behavior.

This is not a video-script policy word-for-word, but it is a useful official standard for what TikTok considers a weak or superficial variation.

For script generation, use the same conservative principle:

- same product + minor text edits = too risky
- same product + genuinely different angle and structure = safer

## Skill enforcement rule

For the same product only:

- reject save when similarity to any prior saved script is `>= 0.70`
- regenerate until similarity falls below `0.70`

For different but similar products:

- allow reuse of archetypes, frameworks, and category logic
- still vary the product-specific scene, proof, and payoff

## Regeneration checklist

To drop similarity below threshold, change at least 3 to 5 of these:

- hook family
- first scene
- product introduction line
- subtitle structure
- shot order
- voiceover syntax and cadence
- emotional payoff
- CTA wording
- use scene

## Sources

- TikTok Community Guidelines: Unoriginal content and FYF ineligibility
- TikTok support: For You feed eligibility
- TikTok Shop seller guidance: Avoiding Duplicate Listings
- TikTok Shop Product Listing Policy
