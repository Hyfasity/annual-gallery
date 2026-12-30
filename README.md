# Annual Gallery · 年度画廊

年报散在各个 App，想一起回看？把截图和几句注解装进一个网页，双击就能逛，断网也能看。

![示例画廊，以下为虚构的阅读记录](preview.jpg)

## 先逛一圈

[下载示例网页](https://github.com/Hyfasity/annual-gallery/releases/latest/download/annual-gallery.html) · [下载项目源码](https://github.com/Hyfasity/annual-gallery/archive/refs/heads/main.zip) · [使用配套 Skill](SKILL.md)

- 悬停底部圆标预览名称，点击切换展厅。手机上可以左右滑动应用栏。
- 点击中间的展品放大，左右键翻页。空格只控制音乐，右上角可单独开关轮播。
- 音乐菜单提供 4 拍或 8 拍翻页。自动翻页静音，手动翻页有音效，按 S 可关闭。
- 可以换成本地音乐。知道 BPM 就填入速度，留空按秒翻页。点击「导出单文件 HTML」另存带配乐的副本。

## 用自己的年报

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

构建和播放都在本机完成。导出的 HTML 包含完整截图、数据和嵌入的音乐。分享前检查昵称、头像、行程、照片元数据和音频授权。请把私人输入和成品保存在仓库外。

配乐按速度排列。《薄雾来信》《半杯日光》《霓虹脉冲》由 Sound 生成。彩蛋《Spacecraft》来自作者自己的原创作曲。仓库收录音乐供画廊播放，未另行授予独立发行或商用授权。交互音效来自 Freesound 的 CC0 素材，出处见 [audio/sfx.js](audio/sfx.js)。
