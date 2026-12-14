# AI Video Prompt Pack AI 视频逐秒提示词包

**AI video charges per second. A vague prompt burns the whole take.
逐秒写清，再点生成。**

Most AI-video prompts fail the same way: one summarized paragraph for a
45-second film. The model fills the gaps itself — wrong ages, wrong faces,
expressions with no cause, a story nobody can follow on first watch. You
regenerate the whole thing and pay again.

This pack is the opposite: a **per-second prompt template** — every second
specifies scene, camera, focal length, lighting, facial micro-expression,
subtitle, and negatives — plus the pre-generation checklist and segmented
workflow we use ourselves after burning real points learning it
(see [docs/lessons.md](docs/lessons.md)).

多数 AI 视频提示词死在同一处：45 秒的片子只给一段概括。模型自己补
空白——年龄错、脸错、表情没来由、第一遍看不懂。整片重来，再付一次钱。
这个包反着来：**逐秒模板**，每一秒写清场景、机位、焦段、光线、微表情、
字幕、负面词，外加生成前检查清单和分段止损流程，都是我们自己烧过
积分换来的（见 [docs/lessons.md](docs/lessons.md)）。

## Free sample in this repo 免费样章

- [`sample/01-urban-romance.md`](sample/01-urban-romance.md) — one complete
  genre chapter, free: 都市爱情 urban romance, a 30-second short broken into
  6 segments × 5s, every second specified, copy-paste prompt blocks
  （中文 + English), reference-image spec, filled checklist.
  一整章免费：都市爱情 30 秒短片，6 段 × 5 秒，逐秒写清，中英提示词
  块可直接粘贴，含参考图规格和填好的检查清单。
- [`templates/per-second-template.md`](templates/per-second-template.md) —
  the blank per-second template for any genre. 空白逐秒模板，任何题材可用。
- [`templates/pre-generation-checklist.md`](templates/pre-generation-checklist.md)
  — the blocking checklist: no generation until every box passes.
  阻断式检查清单：有一项不过，不点生成。
- [`src/check_prompt.py`](src/check_prompt.py) — zero-dependency checker
  that flags missing fields （年龄/机位/焦段/光线/微表情/负面词/字幕）
  in your prompt pack before you spend points:

```bash
git clone https://github.com/huaban28/ai-video-prompt-pack.git
cd ai-video-prompt-pack
python3 src/check_prompt.py sample/01-urban-romance.md
python3 -m unittest discover -s tests
```

Works with HappyWan / Wan / Kling / Veo / Sora-style engines — the template
is engine-neutral, the cost math in the sample uses a points-per-second
example you can swap for your engine's rate.
引擎无关：HappyWan / 万相 / 可灵 / Veo / Sora 都能用，样章里的积分
算法换成你引擎的费率即可。

## Paid pack hypothesis — AI Video Director's Toolkit, $15 one-time USD only (merged with Director Desk) (not for sale yet)

付费包假设：《AI视频导演工具包》$15 一次性（与导演台合并），只收美金，**尚未开卖**，先验证再做。
If it ships, the paid pack adds （付费包计划包含）:

- 5 genre chapters at the sample's depth: 武侠 wuxia, 都市爱情 urban
  romance, 科幻 sci-fi, 悬疑 suspense, 治愈 healing — each with 2 worked
  shorts, per-second tables, and copy-paste blocks.
  5 个题材整章：每章 2 个完整短片逐秒表 + 可粘贴提示词块。
- Character-consistency kit: character sheet spec, age-lock wording,
  reference-image workflow that keeps one face across segments.
  角色一致性套件：角色表规格、年龄锁定写法、跨段同脸参考图流程。
- Segmented stop-loss workflow: 5s segments, redo only the bad one,
  verbatim-submit gate (the exact approved prompt is what gets submitted,
  hash-checked), cost estimator per engine.
  分段止损流程：5 秒一段只重跑坏段、逐字提交门（提交的必须就是
  批准的原文）、各引擎成本估算。
- Debate-question story hooks: endings designed for comment-section
  argument with no standard answer, tied directly to the plot.
  评论区辩论钩子：没有标准答案、且和剧情直接挂钩的结尾设计。

**Validation gate 验证门槛：** shown to 15 AI-video creators; we build
only if ≥3 ask for the checkout link and ≥5 name a specific short they
would use it on. Open an issue if that's you — honest "prompt packs are
everywhere, why yours" answers are useful too.
给 15 位 AI 视频创作者看过，≥3 人要购买链接、≥5 人说出具体要用在
哪部片，才动手做。觉得提示词包满天飞的，也欢迎直说。

## Honest boundaries 诚实边界

- **No viral guarantee.** A good prompt makes the take you paid for match
  the story you approved. It cannot promise views.
  不保证爆款。好提示词只保证你付的钱生成的是你批准的故事。
- **The sample story is original and synthetic.** No real people, no
  borrowed footage, no one else's poster as a cover.
  样章故事为原创虚构，无真人、无借用素材。
- **Points math is an example.** Engine pricing changes; verify your
  engine's current rate before budgeting.
  积分算法是示例，引擎价格会变，预算前核对现价。
- Your reference images and drafts stay yours: `.gitignore` blocks
  `private/` so real faces never get committed by accident.
  参考图和草稿归你自己，`private/` 已被 gitignore 挡住。

## Who made this

Petalworks — indie makers of PocketDesk, SolarDesk, and
[Director Desk](https://github.com/huaban28/director-desk) （导演台）,
the free storyboard walkthrough this pack plugs into: walk the story free
there, then generate with these prompts.
Petalworks 出品，导演台的配套提示词包：先在导演台免费走通故事，
再用这里的逐秒提示词生成。

## License

MIT — see [LICENSE](LICENSE). The free sample and templates are free to
use for your own films, commercial or not.

---

By Petalworks. Not affiliated with HappyWan, Alibaba, Kling, Google, or OpenAI.


## Waitlist

Want launch/update news? [Join the waitlist](https://petalworks.pages.dev/waitlist/?product=director-toolkit&source=github-ai-video-prompt-pack) — one welcome email, then only real news. No spam, unsubscribe anytime.
