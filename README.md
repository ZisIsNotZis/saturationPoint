# 饱和点

技术改变普通人的一天时，谁得到了选择，谁又承担代价？

**[▶ 在线阅读](https://zisisnotzis.github.io/saturationPoint/)**　·　[下载 EPUB（校读版 v2）](https://github.com/ZisIsNotZis/saturationPoint/releases/latest)　·　[反馈问题](https://github.com/ZisIsNotZis/saturationPoint/issues/new)

长篇中文小说，15 卷 644 章。故事从一次换密封圈开始：三号循环泵停了一个多小时，主系统的温度几乎没有变化；林衡算得出二十七点五，却说不清这个数字该由谁付。此后每一卷里，技术都先落在具体的手上和日子上，再落到选择里。

> 许澄把计算结果发给林衡的时候，他正在给三号循环泵换密封圈。
>
> 手机震了一下。
>
> 二十七点五。
>
> 后面跟着一个问号。

[![阅读页打开第 001 章：目录按卷分组，正文为单栏克制白描](docs/screenshot.png)](https://zisisnotzis.github.io/saturationPoint/)

## 开始读

| 想怎么读 | 从哪里开始 |
| --- | --- |
| 在线直接读 | 打开[阅读页](https://zisisnotzis.github.io/saturationPoint/)，等它载入完，目录按卷分组。第 1 章是 `二十七点五`，读完就翻下一章。 |
| 下载 EPUB | 从[发布页](https://github.com/ZisIsNotZis/saturationPoint/releases/latest)取 `saturation-point-v2.epub`，用任意 EPUB 3 阅读器打开。 |
| 完全离线 | 克隆本仓库后在根目录运行 `python3 -m http.server 8000 --bind 127.0.0.1`，打开 `http://127.0.0.1:8000/`；或者直接打开本地的 `index.html`，点左上「选取 EPUB」选 `book/` 里的校读版（需要近期 Chrome 或 Edge）。 |

在线阅读页只向自己所在的站点取那一本书，没有统计、没有外部请求；书和页面都在本仓库里。进度记在当前浏览器的本地存储里，换浏览器或清掉站点数据会从头开始，两版本各自记录进度。

先读第一卷的 `第001章　二十七点五` 和 `第002章　回家的路`，看这个节奏是否合口味，再决定要不要一路读下去。

## 这一版是什么

公开的是**校读版 v2**：全书 15 卷 644 章，在作者原稿基础上只做了 7 处经过前后对照的局部修订，原稿与设计资料留在本地，不公开发布。正文在 `book/saturation-point-v2.epub` 里；阅读页 `index.html` 按章取书，不依赖外部脚本或字体。

第 3 卷留了明确推迟的线索，第 10 卷没有把不同选择者当作同一人，这些是写法，不是漏写。读到具体断点、发现两处说不通的事实或版面缺失，请照着下面的方式提。

## 仓库内容

| 位置 | 内容 |
| --- | --- |
| [index.html](index.html) | 公开阅读页：选卷选章、上下章、进度记忆，直接读 `book/` 里的 EPUB。 |
| [book/](book) | 校读版 v2 的 EPUB。 |
| [check.py](check.py) | 校验 EPUB 结构，以及阅读页与随页文件是否一致。 |
| [docs/screenshot.png](docs/screenshot.png) | 阅读页实拍截图。 |

## 本地验证

需要 Python 3。

```sh
python3 check.py
```

## 反馈

到 [Issues](https://github.com/ZisIsNotZis/saturationPoint/issues/new) 说明卷、章、读到哪一步、哪里走神或不信，以及你预期的样子。反对意见也欢迎，请写具体章节。请不要在 Issue 里贴整章原文。

[更新记录](CHANGELOG.md) · [参与](CONTRIBUTING.md) · [权利说明](LICENSE)
