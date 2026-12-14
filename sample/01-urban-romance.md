# 样章 Sample Chapter — 都市爱情 Urban Romance

《末班便利店》The Last Convenience Store — 30 秒，6 段 × 5 秒，竖屏 9:16。
原创虚构故事。引擎无关，积分算法以 6 分/秒为例（45 秒 = 270 分的常见费率），
换成你引擎的现价即可。

## 为什么是这个结构 Why this structure

- **分段生成**：5 秒一段（约 30 分），坏了只重跑一段。整片一把过，
  一处错全片废——我们为此烧过两次整片的钱。
- **逐秒写清**：每一秒的画面、机位、表情、字幕都定死，模型没有
  自由发挥的空间去把 17 岁写成成年、把心动写成面瘫。
- **第一遍看懂**：一镜一个信息点，大字幕。观众划走只需要一秒，
  看不懂的片子没有第二遍。
- **辩论钩子**：结尾留一个没有标准答案、且和剧情直接挂钩的问题。

## 故事 Story（先讲清，再生成）

雨夜，便利店。女主（26 岁，插画师）连续第七晚在同一时间买同一瓶
热牛奶——她在等一个只在雨夜出现的人。男主（28 岁，急诊医生）推门
进来，浑身湿透，手里攥着一把伞：七天前她借给他的。他把伞放回
柜台，说「物归原主」。她笑：「伞是借口，你才是。」他愣住，然后
把热牛奶推回给她：「那这瓶，我请。」窗外雨停了。
辩论钩子：**借伞还伞，是体面，还是怂？**

人物：俊男美女是门槛，观众对普通脸划走更快；年龄必须写进每一镜，
不写年龄，模型默认给你一张中年脸。
女主 26 岁：清秀，低马尾，米色针织衫。男主 28 岁：清俊，短发，
深灰风衣，左手腕有旧表。参考图：每人一张正面大脸 + 一张全身，
资产图锁定，跨段复用同一张。

## 逐秒表 Per-second breakdown

### Segment 1 — 雨夜进店 (0–5s)
- 年龄 age: 女主 26 岁，男主不入镜
- 机位 camera: 店内固定机位，门框构图，前景货架遮挡
- 焦段 focal: 35mm，浅景深
- 光线 lighting: 便利店冷白荧光，玻璃门上雨痕反光，门外深蓝夜色
- 微表情 micro-expression: 她盯着门口，期待又怕落空，手指无意识敲柜台
- 字幕 subtitle: 第七个雨夜。她又来了。
- 负面 negative: no text, no watermark, no extra people, no deformed hands

| 秒 | 画面 | 镜头 | 表情/动作 | 字幕 |
|---|---|---|---|---|
| 0–1 | 玻璃门雨痕，门铃轻响 | 固定，门框构图 | 她猛地抬头 | 第七个雨夜 |
| 1–2 | 她站在热饮柜前 | 缓慢推近 | 期待落空，肩膀塌下 | 她又来了 |
| 2–3 | 手拿起热牛奶 | 特写手部 | 手指敲瓶身 | 同一瓶热牛奶 |
| 3–4 | 她看向时钟 23:47 | 摇镜到时钟 | 抿嘴，自嘲地笑 | 同一个时间 |
| 4–5 | 门外雨幕，无人 | 拉远 | 她转身走向收银台 | 等一个不会来的人？ |

提示词块 Prompt block（粘贴用）:
```text
竖屏9:16，电影感。雨夜便利店内，26岁清秀女生低马尾米色针织衫，
站在热饮柜前拿起一瓶热牛奶，频频看向玻璃门，期待又怕落空，
手指无意识敲瓶身。机位固定门框构图，前景货架遮挡，35mm浅景深，
冷白荧光灯，玻璃门雨痕反光，门外深蓝夜色，手持轻微晃动。
负面：no text, no watermark, no extra people, no deformed hands,
no cartoon, no oversaturated colors
```
```text
Vertical 9:16, cinematic. Rainy night convenience store interior,
26-year-old pretty woman, low ponytail, beige knit sweater, picks up
a bottle of hot milk, keeps glancing at the glass door, hopeful and
afraid of disappointment, fingers tapping the bottle. Locked-off
camera framed by the doorway, foreground shelf occlusion, 35mm,
shallow depth of field, cold fluorescent light, rain streaks on
glass, deep blue night outside, subtle handheld sway.
Negative: no text, no watermark, no extra people, no deformed hands,
no cartoon, no oversaturated colors
```

### Segment 2 — 他推门进来 (5–10s)
- 年龄 age: 男主 28 岁，女主 26 岁
- 机位 camera: 过肩镜头，从她肩后拍门口
- 焦段 focal: 50mm
- 光线 lighting: 门开瞬间冷风卷雨，门外路灯暖光切进来
- 微表情 micro-expression: 他看见她，先愣后笑，笑意压不住
- 字幕 subtitle: 门开了。是他。
- 负面 negative: no text, no watermark, no extra people, no wet-look glamour

| 秒 | 画面 | 镜头 | 表情/动作 | 字幕 |
|---|---|---|---|---|
| 5–6 | 门被推开，风铃响 | 过肩固定 | 她僵住 | 门开了 |
| 6–7 | 男主浑身湿透进门 | 推近 | 他甩了甩头发上的水 | 是他 |
| 7–8 | 他手里攥着一把伞 | 特写伞柄 | 握得很紧 | 还带着那把伞 |
| 8–9 | 两人隔店对视 | 双人中景 | 他先笑，她没忍住也笑 | 七天了 |
| 9–10 | 他走向收银台 | 跟拍半步 | 步子放慢 | — |

提示词块 Prompt block:
```text
竖屏9:16，电影感。便利店内过肩镜头，26岁女生肩后望向门口，
28岁清俊男生短发深灰风衣浑身湿透推门进来，手里紧攥一把伞，
看见她先愣后笑。50mm，门开瞬间路灯暖光切入冷白店内，
雨丝被风卷进门。负面：no text, no watermark, no extra people,
no deformed hands, no cartoon
```
```text
Vertical 9:16, cinematic. Over-the-shoulder from a 26-year-old
woman toward the door; a handsome 28-year-old man, short hair,
dark grey trench coat, soaked, pushes in gripping an umbrella,
sees her, freezes, then smiles. 50mm, warm streetlight cutting
into cold fluorescent interior, rain blown through the door.
Negative: no text, no watermark, no extra people, no deformed
hands, no cartoon
```

### Segment 3 — 物归原主 (10–15s)
- 年龄 age: 男主 28 岁，女主 26 岁
- 机位 camera: 柜台侧面双人中景，缓慢横移
- 焦段 focal: 40mm
- 光线 lighting: 柜台上方暖色吊灯，两人脸部柔光
- 微表情 micro-expression: 他故作镇定，耳根发红；她挑眉看穿
- 字幕 subtitle: 「物归原主。」
- 负面 negative: no text, no watermark, no extra people, no exaggerated acting

| 秒 | 画面 | 镜头 | 表情/动作 | 字幕 |
|---|---|---|---|---|
| 10–11 | 他把伞放在柜台上 | 中景横移 | 动作郑重得过分 | 「物归原主。」 |
| 11–12 | 伞尖滴水，在台面洇开 | 特写 | — | — |
| 12–13 | 她看着伞，又看他 | 推近她的脸 | 挑眉，忍笑 | 「就为还伞？」 |
| 13–14 | 他耳根红了 | 推近他的脸 | 眼神躲闪 | 「……嗯。」 |
| 14–15 | 她把热牛奶放在伞旁边 | 俯拍柜台 | 两件东西并排 | — |

提示词块 Prompt block:
```text
竖屏9:16，电影感。便利店柜台侧面双人中景，28岁男生把一把湿伞
郑重放在柜台上，耳根发红故作镇定；26岁女生挑眉忍笑看着他。
40mm缓慢横移，柜台暖色吊灯柔光，伞尖滴水。克制表演，小动作。
负面：no text, no watermark, no extra people, no exaggerated
acting, no deformed hands
```
```text
Vertical 9:16, cinematic. Two-shot at a convenience store counter,
28-year-old man solemnly places a wet umbrella on the counter,
ears turning red, pretending calm; 26-year-old woman raises an
eyebrow, suppressing a smile. 40mm slow lateral move, warm pendant
light over the counter, water dripping from the umbrella tip.
Restrained acting, small gestures.
Negative: no text, no watermark, no extra people, no exaggerated
acting, no deformed hands
```

### Segment 4 — 伞是借口 (15–20s)
- 年龄 age: 女主 26 岁，男主 28 岁
- 机位 camera: 女主面部特写转男主反应特写
- 焦段 focal: 85mm，极浅景深
- 光线 lighting: 暖光，背景货架虚化成光斑
- 微表情 micro-expression: 她说完自己先脸红；他瞳孔微缩，呼吸停一拍
- 字幕 subtitle: 「伞是借口，你才是。」
- 负面 negative: no text, no watermark, no extra people, no beauty-filter skin

| 秒 | 画面 | 镜头 | 表情/动作 | 字幕 |
|---|---|---|---|---|
| 15–16 | 她深吸一口气 | 面部特写 | 下定决心 | — |
| 16–17 | 她直视他 | 特写不动 | 「伞是借口」 | 伞是借口 |
| 17–18 | 她耳尖红了 | 特写 | 「你才是。」 | 你才是 |
| 18–19 | 切他：愣住 | 反应特写 | 呼吸停一拍 | — |
| 19–20 | 他低下头笑出声 | 特写 | 肩膀轻轻抖 | — |

提示词块 Prompt block:
```text
竖屏9:16，电影感面部特写，85mm极浅景深。26岁清秀女生直视镜头
方向，鼓起勇气说话，说完耳尖发红；切28岁男生反应特写，愣住，
呼吸停一拍，低头笑出声。暖光，背景货架虚化光斑，真实皮肤质感。
负面：no text, no watermark, no beauty-filter skin, no cartoon,
no exaggerated acting
```
```text
Vertical 9:16, cinematic facial close-ups, 85mm, very shallow
depth of field. A pretty 26-year-old woman speaks with gathered
courage, ears reddening; cut to a 28-year-old man's reaction,
stunned, breath catching, then laughing softly with head bowed.
Warm light, shelf bokeh behind, real skin texture.
Negative: no text, no watermark, no beauty-filter skin, no
cartoon, no exaggerated acting
```

### Segment 5 — 这瓶我请 (20–25s)
- 年龄 age: 男主 28 岁，女主 26 岁
- 机位 camera: 柜台俯拍转双人中景
- 焦段 focal: 40mm
- 光线 lighting: 暖吊灯，窗外雨声渐弱
- 微表情 micro-expression: 他推牛奶的手稳了，眼神坦然；她眼睛亮起来
- 字幕 subtitle: 「那这瓶，我请。」
- 负面 negative: no text, no watermark, no extra people, no deformed hands

| 秒 | 画面 | 镜头 | 表情/动作 | 字幕 |
|---|---|---|---|---|
| 20–21 | 他把热牛奶推向她 | 俯拍柜台 | 手很稳 | 「那这瓶」 |
| 21–22 | 两人手在瓶身两侧 | 特写 | 指尖差一点碰到 | 「我请。」 |
| 22–23 | 她抬头看他 | 中景 | 眼睛亮起来 | — |
| 23–24 | 他坦然回望 | 中景 | 不再躲闪 | 「明天，还下雨吗？」 |
| 24–25 | 她笑出声 | 推近 | 点头 | 「下。我带伞。」 |

提示词块 Prompt block:
```text
竖屏9:16，电影感。便利店柜台俯拍，28岁男生把一瓶热牛奶稳稳
推向26岁女生，两人指尖在瓶身两侧差一点碰到；转双人中景，
她眼睛亮起来，他坦然回望不再躲闪。40mm，暖吊灯，窗外雨渐弱。
负面：no text, no watermark, no extra people, no deformed hands
```
```text
Vertical 9:16, cinematic. Top-down on a store counter, a
28-year-old man steadily slides a bottle of hot milk toward a
26-year-old woman, fingertips almost touching on either side;
two-shot, her eyes light up, he meets her gaze without flinching.
40mm, warm pendant light, rain fading outside.
Negative: no text, no watermark, no extra people, no deformed hands
```

### Segment 6 — 雨停了 (25–30s)
- 年龄 age: 女主 26 岁，男主 28 岁
- 机位 camera: 店外固定全景，玻璃窗框构图
- 焦段 focal: 28mm
- 光线 lighting: 雨停，湿地面反射霓虹，夜空透出深蓝
- 微表情 micro-expression: 两人隔窗相视而笑，不说话
- 字幕 subtitle: 借伞还伞，是体面，还是怂？
- 负面 negative: no text, no watermark, no extra people, no cartoon

| 秒 | 画面 | 镜头 | 表情/动作 | 字幕 |
|---|---|---|---|---|
| 25–26 | 店外，雨停了 | 固定全景 | 湿地面反光 | 雨停了 |
| 26–27 | 隔窗看见两人并肩 | 缓慢推近 | 她抱着牛奶，他拿着伞 | — |
| 27–28 | 两人相视而笑 | 推近至中景 | 不说话 | — |
| 28–29 | 画面渐暗，留字幕位 | 固定 | — | 借伞还伞 |
| 29–30 | 黑场大字幕 | — | — | 是体面，还是怂？ |

提示词块 Prompt block:
```text
竖屏9:16，电影感。雨停后的便利店外景，28mm固定全景，湿地面
反射霓虹，隔着玻璃窗看见26岁女生抱着热牛奶与28岁男生并肩，
相视而笑不说话，缓慢推近。夜空深蓝，画面下部留字幕空间。
负面：no text, no watermark, no extra people, no cartoon,
no oversaturated colors
```
```text
Vertical 9:16, cinematic. Convenience store exterior after rain,
28mm locked-off wide shot, wet pavement reflecting neon, through
the window a 26-year-old woman holding hot milk stands beside a
28-year-old man, smiling at each other in silence, slow push-in.
Deep blue night sky, subtitle space at frame bottom.
Negative: no text, no watermark, no extra people, no cartoon,
no oversaturated colors
```

## 成本与止损 Cost & stop-loss

- 6 段 × 5 秒 × 6 分/秒 = **180 分**一遍过。整片 30 秒一把过也是
  180 分——区别在坏段重跑：分段坏一段只花 30 分重跑，整片坏一处
  全片 180 分重来。
- 提交前逐字核对：提交的提示词必须就是批准的原文，不许临场概括、
  不许「优化」成一句话。概括一次，整段的钱就白花一次。
- 每段生成后先验收再生成下一段：脸对不对、年龄对不对、字幕位
  留没留。不合格当场重跑这一段，不要攒到最后。

## 生成前检查（本章已填）Pre-generation checklist, filled

- [x] 故事一句话讲清：借伞还伞的双向试探
- [x] 每镜一个信息点，静音能看懂
- [x] 年龄写进每一镜（26 / 28）
- [x] 参考图锁定：每人正面大脸 + 全身，跨段复用
- [x] 逐秒表完整，提示词块与逐秒表一致
- [x] 字幕大字、一镜一句、留字幕位
- [x] 旁白/对白标明谁对谁说
- [x] 负面词每段都有
- [x] 成本算过：180 分，坏段重跑 30 分/段
- [x] 结尾辩论钩子与剧情直接挂钩
