# 一起读

[报告断点或提建议](https://github.com/ZisIsNotZis/saturationPoint/issues/new)。请写明卷号、章号、读到哪一段、哪里走神或不信，以及你预期会怎样。反对意见欢迎，最好带着具体章节。请不要在 Issue 里贴整章原文。

如果要改阅读页或校验脚本：

- 阅读页必须是自包含的单文件 HTML，不引用外部脚本、样式或字体，只向同站点取 `book/` 里的 EPUB。
- 换 EPUB 时，同时更新 `index.html` 里的 SHA-256 与 `book/` 中的文件，并让 `README.md` 的版本说明一致。
- 提交前运行 `python3 check.py`。
- 不要提交个人阅读进度、设计资料或未公开的原稿内容。
