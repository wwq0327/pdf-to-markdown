# pdf-to-markdown

PDF 扫描书转 Markdown。解决扫描版 PDF（本质是图片序列）的文字提取问题，通过 PaddleOCR 排式解析 API 识别并结构化输出。

适用场景：中文扫描书籍、教学专著、学术文献。

## 依赖

```bash
pip install pymupdf requests
```

API 配置：复制 `.env.example` 为 `.env`，填入 API URL 和 Token。

## 用法

### 拆分 PDF

```bash
python3 scripts/split_pdf.py <pdf路径> [每块页数] [输出目录]
```

默认每块 30 页。

### 处理分块（手动）

```bash
python3 scripts/process_chunk.py <chunk路径> <输出目录>
```

### 合并

```bash
python3 scripts/merge_output.py <分块输出目录> <合并输出路径>
```

### 并行处理（推荐）

对 300+ 页的大书，拆分为多个分块后，为每组 5-7 个分块启动子代理并行调用 API，全部跑完后再合并。

## 项目结构

```
scripts/
├── split_pdf.py      — PDF 切块
├── process_chunk.py  — 调用 PaddleOCR API 处理单块
└── merge_output.py   — 合并所有分块输出
.env.example          — API 配置模板
```

## Claude Code Skill

安装为 skill 后可直接对 Claude 说「把这个 PDF 转成 markdown」。skill 文件在 `~/.claude/skills/pdf-to-markdown/SKILL.md`，scripts 软链到本项目。
