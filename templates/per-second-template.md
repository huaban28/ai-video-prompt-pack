# 逐秒模板 Per-second template

复制本文件，一段一个 Segment 块。字段缺一不可——跑
`python3 src/check_prompt.py <你的文件>` 检查完整性再生成。
Copy this file, one Segment block per clip. Every field is required;
run the checker before spending points.

## 开拍前 Before you start

- 一句话故事：<谁，想要什么，阻碍是什么，结尾如何解决——必须是
  真实世界能发生的事>
- 辩论钩子：<没有标准答案、与剧情直接挂钩的问题>
- 人物表：<每人：年龄（写数字）、长相、服装、标志物；参考图
  正面大脸 + 全身各一张，跨段复用>
- 总时长 / 分段：<如 30 秒 = 6 段 × 5 秒>；成本：<秒 × 费率>

### Segment 1 — <段名> (0–5s)
- 年龄 age: <每个入镜人物的确切年龄，如 女主 26 岁>
- 机位 camera: <固定/推近/跟拍/过肩/俯拍 + 构图，如门框构图、前景遮挡>
- 焦段 focal: <如 35mm / 50mm / 85mm + 景深>
- 光线 lighting: <光源、色温、方向，如冷白荧光 + 门外暖路灯>
- 微表情 micro-expression: <表情及其来由，如期待落空所以肩膀塌下>
- 字幕 subtitle: <一镜一句大字幕；对白标明谁对谁说>
- 负面 negative: no text, no watermark, no extra people, <本镜特有>

| 秒 | 画面 | 镜头 | 表情/动作 | 字幕 |
|---|---|---|---|---|
| 0–1 |  |  |  |  |
| 1–2 |  |  |  |  |
| 2–3 |  |  |  |  |
| 3–4 |  |  |  |  |
| 4–5 |  |  |  |  |

提示词块 Prompt block（中文）:
```text
竖屏9:16，电影感。<场景>，<年龄+人物+服装>，<动作>，
<表情及来由>。机位<…>，焦段<…>，光线<…>。
负面：no text, no watermark, no extra people, <…>
```

Prompt block (English):
```text
Vertical 9:16, cinematic. <scene>, <age + character + outfit>,
<action>, <expression with its cause>. Camera <...>, <focal length>,
lighting <...>.
Negative: no text, no watermark, no extra people, <...>
```

## 下一段 Next segment
复制 Segment 1 的全部字段，标题改成 Segment 2、Segment 3……逐段填写。
年龄每一镜都要写，不写模型就给你默认中年脸。
