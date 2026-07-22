<div align="center">

# StudyMate · 智能学习助手

<p align="center">
  专为<strong>中考 · 高考 · 考公</strong>打造的AI学习伙伴
</p>

<p align="center">
  <a href="#-快速开始"><b>快速开始</b></a> ·
  <a href="#-功能介绍"><b>功能介绍</b></a> ·
  <a href="#-技术栈"><b>技术栈</b></a> ·
  <a href="#-常见问题"><b>常见问题</b></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Next.js-16-000000?logo=next.js" alt="Next.js">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License">
</p>

</div>

---

## StudyMate 是什么？

StudyMate 是一个面向中文学生的**本地化AI学习辅助平台**。它可以作为你的私人 tutor，帮你解答题目、整理笔记、生成练习题、管理学习资料。

你上传的讲义、真题、笔记等资料会存入本地知识库，AI 基于这些资料回答你的问题，不会超出你提供的范围。

---

## 快速开始

### 前置要求

- Python 3.11+
- Node.js 20+
- 一个兼容 OpenAI 的 API Key（如联达AI、DeepSeek 等）

### 安装

```bash
# 1. 克隆项目
git clone https://github.com/xzj220/StudyMate.git
cd StudyMate

# 2. 创建虚拟环境
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate

# 3. 安装依赖
pip install -e .
cd web && npm install --legacy-peer-deps && cd ..

# 4. 初始化配置
studymate init

# 5. 启动
studymate start
```

打开浏览器访问 `http://localhost:3782` 即可使用。

---

## 功能介绍

### AI 对话

支持普通问答、深度解题、知识点讲解等多种模式。AI 会基于你上传的学习资料回答问题。

### 知识库

上传 PDF、Word、PPT、Excel 等格式的学习资料，AI 在对话中会自动检索相关内容。

支持的知识库引擎：
- **LlamaIndex** — 基于向量检索，适合一般学习资料
- **PageIndex** — 基于页面级检索，引用来源更精确
- **LightRAG** — 基于知识图谱，适合关联性强的知识点

### 学习空间

- **笔记** — 保存和整理学习笔记
- **错题本** — 记录错题和解析
- **学习路径** — 制定学习计划并跟踪进度
- **记忆系统** — AI 记录你的学习历史，个性化推荐

### 其他工具

- **智能写作** — 辅助撰写作文、报告等
- **书籍生成** — 将学习资料汇编成互动电子书
- **练习题生成** — 基于知识库自动出题
- **可视化** — 将知识点生成图表、思维导图
- **学习分析** — 查看学习趋势和薄弱环节

---

## 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | Next.js 16, React 19, TypeScript |
| 后端 | FastAPI (Python 3.11+) |
| 向量检索 | LlamaIndex, FAISS |
| RAG 引擎 | LlamaIndex / GraphRAG / LightRAG |
| AI 模型 | 兼容 OpenAI API 格式的模型 |
| 数据库 | 本地文件系统（无需安装数据库） |

---

## 常见问题

**Q: 需要联网吗？**

启动时需要联网配置 AI 模型。后续对话中，如果关闭了联网搜索工具，AI 完全基于本地知识库回答。

**Q: 能识别手写笔记吗？**

支持图片上传，AI 可以识别图片中的文字内容。

**Q: 数据安全吗？**

所有学习资料存储在本地 `data/` 目录，不会上传到云端。API Key 也存储在本地配置文件中。

**Q: 支持哪些文件格式？**

PDF、Word（docx）、Excel（xlsx）、PPT（pptx）、Markdown、TXT、图片、CSV 等 116 种格式。

---

<div align="center">
  <p>StudyMate &copy; 2026</p>
</div>

---

## 项目来源

本项目基于 [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor)（ Apache-2.0 协议）进行二次开发，在保留原项目架构的基础上进行了以下改进：

- 品牌本土化（DeepTutor → StudyMate）
- 界面语言切换为中文
- 对接国内 AI 服务商（联达AI）
- 修复 embedding 模型配置
- 添加学习分析模块
- 适配国内考试场景（中考 / 高考 / 考公）

原项目由香港大学数据科学实验室（HKUDS）开发，特此致谢。
