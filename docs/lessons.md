# 我们烧积分换来的教训 Lessons paid for in points

去标识化的真实复盘。数字是积分（某引擎 45 秒 = 270 分的费率），
换成你的引擎同理：按秒收费，错一次付一次。

De-identified, from our own runs. Points at a 45s = 270pts rate;
swap in your engine's pricing — the shape of the loss is the same.

## 1. 概括提示词 = 整片报废（烧了 540 分）

两次整片生成，提交的都不是逐秒原文，而是被「总结」成一两句话的
版本。结果：故事面目全非，270 分一次，两次 540 分全废。
教训：**提交的必须就是批准的原文**，逐字核对。任何「帮你优化成
一句话」都是烧钱。付费包里的逐字提交门就是为这个设的。

A summarized prompt is not a shorter prompt, it is a different film.
We paid 270pts twice to learn: submit the approved text verbatim.

## 2. 整片一把过 vs 分段止损

45 秒整片生成，任何一处错（脸崩、年龄错、剧情跑偏）整片重来。
改成 5 秒一段（30 分/段）后，坏段只重跑坏段；其余段保留。
同样的总时长，止损成本从 270 分降到 30 分。

Segment at 5s. A bad segment costs 30pts to redo; a bad whole film
costs the whole film.

## 3. 不写年龄，模型给你中年脸

少年角色没写年龄，生成出来是成年女性；同框两人年龄差消失。
教训：**年龄写成数字，写进每一镜**，参考图再锁一遍脸。
检查器把「年龄」设为必填字段就是这个原因。

No age in the prompt = the model's default adult face. Write the
number, every shot, and lock it with a reference image.

## 4. 表情没有来由 = 面瘫或夸张

只写「她很感动」，模型要么面无表情要么哭得夸张。写清来由——
「听见他说物归原主，她挑眉忍笑，因为她知道伞只是借口」——
微表情才成立。逐秒表里每一格表情都要带原因。

An expression without a cause renders as blank or melodrama.
Give every micro-expression its reason.

## 5. 第一遍看不懂，就没有第二遍

早期版本一镜塞三个信息点、字幕小、旁白和画面对不上，观众
（包括我们自己）第一遍没看懂，辩论钩子再好也没人接。
教训：一镜一个信息点，大字幕，旁白必须对应当前画面；
钩子问题必须和剧情直接挂钩。

One point per shot, large subtitles, narration matched to the
frame. A debate hook only works if the story landed first.

## 6. 先免费走通，再付费生成

故事没顺就生成，是最贵的排练方式。先用分镜图 + 字幕 + 推拉
做免费低清走通（导演台就是干这个的），静音看懂了，再按逐秒表
生成。生成前检查清单的每一项，都是上面某次烧钱的对应防线。

Walk it free with storyboards first. Every box on the checklist
exists because skipping it once cost real points.
