# 水果调研skill

`fruit-variety-research` 是一个面向水果品种调研的 Codex 技能。它固定使用六个部分，并要求重要、可核查的事实附编号来源，优先引用政府、高校、科研机构和标准资料。

## 固定结构

1. 品种部分
2. 主要产地
3. 口感特点
4. 种植特点
5. 市场情况
6. 资料来源

## 主要能力

- 区分品种典型值、试验样本、消费测评和全国统计；
- 区分地头价、批发价、零售价和礼盒单果价；
- 防止把多品种合计数据误写成单品种数据；
- 对推算值、分析判断和商业风险单独标明；
- 交付偏 A4 PDF、可编辑 HTML 或用户指定的文档格式；
- 使用脚本检查六部分结构、引用编号和来源链接。

## 安装

将本目录放到 Codex 技能目录：

```text
$CODEX_HOME/skills/fruit-variety-research/
```

如果 `CODEX_HOME` 未设置，通常使用：

```text
~/.codex/skills/fruit-variety-research/
```

安装后可显式调用：

```text
$fruit-variety-research
```

## 使用

示例请求：

```text
使用 $fruit-variety-research 调研阳光玫瑰葡萄，按固定六部分生成一份面向普通读者的报告。
```

技能的完整执行规范见 [SKILL.md](SKILL.md)，来源规则和页面蓝图见 [references/source-policy.md](references/source-policy.md)。

## 校验

对 HTML 成品运行：

```bash
python scripts/validate_report.py path/to/report.html
```

脚本检查：

- 六个一级标题是否齐全且顺序正确；
- 是否存在足够的编号引用；
- 是否列出可点击来源 URL；
- 来源部分是否写明检索口径。

结构校验通过不代表事实已经核验，仍需人工检查样本、单位、发布时间和市场口径。
