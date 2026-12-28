# One-page evidence card | OpenAI Agents SDK MCP dependency floor

Status: public-safe candidate, not yet uploaded.

## Publicly verifiable repair chain

- OpenAI Agents Python PR [#5431](https://github.com/openai/openai-agents-python/pull/5431) is marked merged.
- The PR describes a dependency metadata fix for the affected MCP releases and requires MCP 1.30.0 or later while excluding affected 2.0 and 2.1 releases.
- The public `pyproject.toml` for [v0.25.0](https://raw.githubusercontent.com/openai/openai-agents-python/v0.25.0/pyproject.toml) contains the patched MCP constraint.
- The public `pyproject.toml` for [v0.30.0](https://raw.githubusercontent.com/openai/openai-agents-python/v0.30.0/pyproject.toml) retains the same MCP floor and exclusions.

## My contribution boundary

The owner reports that they identified and submitted the dependency-boundary issue through the official security channel, then tracked the public PR and release metadata. That submission history is owner-reported in this card and is not presented as an independently published GitHub fact.

AI assistance was used for report structure, public-source checking, timeline organization and evidence formatting. The upstream PR was authored and merged by the upstream maintainer. This card does not claim to have written the PR or to have received an employment, research or adoption decision.

## What this card demonstrates

It demonstrates a traceable security-report follow-up with a public repair chain and explicit attribution limits. It can support a technical conversation or a small evaluation task.

## What it does not demonstrate

It does not by itself establish production programming ability, independent upstream maintenance, research qualification, hiring, or adoption of the broader continuity architecture.
