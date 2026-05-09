# pdf-to-markdown

PDF 扫描书转 Markdown。解决扫描版 PDF（本质是图片序列）的文字提取问题，通过 PaddleOCR 排式解析 API 识别并结构化输出。

适用场景：中文扫描书籍、教学专著、学术文献。

## 快速开始

```bash
pip install pymupdf requests
```

复制 `.env.example` 为 `.env`，填入 API 信息：

```
API_URL=https://your-api/layout-parsing
TOKEN=your-token
```

## 使用方式

### 1. 拆分 PDF

```bash
python3 scripts/split_pdf.py <pdf路径> [每块页数] [输出目录]
```

默认每块 30 页。

### 2. 处理（调用 API）

```bash
python3 scripts/process_chunk.py <chunk路径> <输出目录>
```

### 3. 合并

```bash
python3 scripts/merge_output.py <分块输出目录> <合并输出路径>
```

### 并行处理

300+ 页的大书，拆分为多个分块后，为每组 5-7 个分块启动并行任务调用 API，全部跑完后再合并。

## 项目结构

```
scripts/
├── split_pdf.py      — PDF 切块
├── process_chunk.py  — 调用 PaddleOCR API 处理单个分块
└── merge_output.py   — 合并所有分块输出
.env.example          — API 配置模板（需复制为 .env 并填入密钥）
```

## License

MIT
