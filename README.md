# Annual Gallery · 年度画廊

年报散在各个 App，想一起回看？把截图和几句注解装进一个网页，双击就能逛，断网也能看。

![虚构示例的入场展墙](foyer.jpg)

## Hyfasity-annual-gallery

下载并解压[完整源码](https://github.com/Hyfasity/annual-gallery/archive/refs/heads/main.zip)，将含有 `SKILL.md` 的文件夹命名为 `hyfasity-annual-gallery`，放到所用 AI 的技能目录。Codex 用户可放到 `~/.codex/skills/hyfasity-annual-gallery/`，重新启动后在技能列表中选择 **Hyfasity-annual-gallery**。旧版用户请替换原来的技能目录，避免重复加载。

上传年报录屏或提供本地路径，输入以下指令即可开始。

> 使用 Hyfasity-annual-gallery Skill 制作年度报告画廊

## 从一段录屏开始

打开勿扰模式，每个 App 的年度报告从封面录到结尾。等动画停稳，每页多停两三秒。把录屏或已有截图交给装有本项目 Skill 的 AI，说「帮我做一个年度画廊」。它会先确认画廊署名，提取清晰页面，确认不确定的数字，再做一版样张。不要录进地址、支付信息或弹窗。

## 先逛一圈

[下载示例网页](https://github.com/Hyfasity/annual-gallery/releases/latest/download/annual-gallery.html) · [下载项目源码](https://github.com/Hyfasity/annual-gallery/archive/refs/heads/main.zip) · [使用配套 Skill](SKILL.md)

- 点击流动展墙进入。左上角可改署名，支持匿名。署名也会出现在分享图，修改保存在本机浏览器。配乐默认开启，浏览器拦截时点击「进入画廊」即可开始。
- 悬停底部圆标预览名称，点击切换展厅。手机上可以左右滑动应用栏。
- 点击中间的展品放大，左右键翻页，点空白处缩回。空格只控制音乐，右上角可单独开关轮播。
- 右上角依次是配乐、分享和卡点，卡点按钮轮换八拍、四拍与暂停。自动翻页静音，手动翻页有音效，按 S 可关闭。
- 可以换成本地音乐。知道 BPM 就填入速度，留空按秒翻页。自选音乐只在本次浏览内播放。
- 点击「分享」制作 3∶4 单张展签或按 App 自选的汇总长图，先预览再复制或保存 PNG。剪贴板需要浏览器授权。

![虚构数据展厅](preview.jpg)

## 用自己的年报

在 JSON 顶层设置 `displayName` 指定初始署名，留空则匿名。

需要 Python 3.10 或以上版本，无第三方依赖。在项目根目录运行以下命令可以重建虚构示例。

~~~sh
python build.py
~~~

双击打开生成的 `dist/gallery.html`。要制作自己的版本，在仓库外新建一个私人文件夹，放入截图和 `cards.json`。也可以参照 [example.json](example.json) 增加分组。

~~~json
{
  "year": 2026,
  "apps": [
    {
      "name": "阅读",
      "mark": "读",
      "accent": "#d8b47c",
      "exhibits": [
        {
          "image": "book.png",
          "title": "春天的书架",
          "value": "12 本",
          "detail": "给未来的自己留一句话。",
          "tags": ["春天"]
        }
      ]
    }
  ]
}
~~~

~~~sh
python build.py ../private/cards.json -o ../private/gallery.html
~~~

图片路径相对于 JSON 文件，支持 PNG、JPEG 和 WebP。省略 image 会按 value 自动生成图形展品。一个展厅放三张以上时可以看到完整的三联画布局。

## 隐私和素材

构建和播放都在本机完成。构建出的 HTML 包含完整截图、数据和嵌入的音乐。分享前检查昵称、头像、行程、照片元数据和音频授权。请把私人输入和成品保存在仓库外。

配乐按速度排列。《薄雾来信》《半杯日光》《霓虹脉冲》由 Sound 生成。彩蛋《Spacecraft》来自作者自己的原创作曲。仓库收录音乐供画廊播放，未另行授予独立发行或商用授权。交互音效来自 Freesound 的 CC0 素材，出处见 [audio/sfx.js](audio/sfx.js)。
