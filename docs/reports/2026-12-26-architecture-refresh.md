# 架构更新证据边界 · 2026-12-26

> 证据等级：公开架构更新说明与外部接口核对。不是运行时回归测试，不是生产稳定性结论。

## 1. 已有公开资产

- 意图入口、目标编译、审计环、证据优先和记忆批准边界见 [weft-audit 架构文档](https://github.com/weft-audit/weft-audit/blob/main/docs/architecture.md)。
- 对话者的四层记忆、判断清单、撞点账和成长/漂移边界见 [dialogist.md](../../dialogist.md)。
- 单入口只读实跑的实际边界见 [2026-10-21 实跑记录](2026-10-21-live-intent-entry.md)。

## 2. 本次更新判断

治理原则仍然有效，但运行时需要补齐：

1. project/task/session/run/trace/span/evidence/decision/memory 的统一来源链；
2. 崩溃后的 `unknown_after_crash`、恢复与重试分离；
3. 结构化 tracing 与 GenAI 语义对齐；
4. MCP/工具的 capability、审批、网络和幂等性登记；
5. 记忆版本、来源、撤回和所有者批准记录。

## 3. 外部接口参考

- [OpenAI Agents overview](https://developers.openai.com/api/docs/guides/agents)
- [OpenAI Agents SDK](https://developers.openai.com/api/docs/guides/agents/sdk)
- [OpenAI integrations and observability](https://developers.openai.com/api/docs/guides/agents/integrations-observability)
- [OpenAI Agents tracing](https://developers.openai.com/api/docs/guides/agents-api/tracing)
- [OpenTelemetry GenAI semantic conventions](https://github.com/open-telemetry/semantic-conventions-genai)
- [DeepSeek Harness](https://www.deepseek.com/harness/en/)

## 4. 证据限制

本报告是更新设计，不是实现证明。没有新增真实模型运行、生产写操作、并发、断线恢复或 OpenTelemetry trace 回读。旧的自定义 JSONL 不被改写成标准 tracing。任何实现仍需独立运行、脱敏和回读后才能进入“已验证”状态。
