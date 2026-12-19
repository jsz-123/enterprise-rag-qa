# 企业知识库 RAG 问答系统

基于检索增强生成（RAG）的企业制度问答系统：文档切分入库 → 向量检索 → 引用溯源 → SSE 流式回答。

## 技术栈

- 后端：Python、FastAPI、LangChain、Milvus（pymilvus）、阿里云通义 Embedding、DeepSeek、SSE
- 前端：Vue 3、Vite、Pinia、Element Plus、Axios

## 目录结构

```
backend/        后端服务（FastAPI）
  app/          检索、向量库、模型封装与接口
  requirements.txt
docs/           示例知识库文档
frontend/       前端（Vue 3 + Vite）
项目讲解文档.md   架构与实现说明
```

## 本地运行

### 1. 后端

```bash
cd backend
pip install -r requirements.txt
# 复制环境变量模板并填写 API Key
cp app/.env.example app/.env
uvicorn app.main:app --reload --port 8080
```

前提：
- 本地已启动 Milvus（默认 `http://localhost:19530`）
- 已配置可用的大模型与 Embedding API Key（OpenAI 兼容接口）

### 2. 前端

```bash
cd frontend
npm install
npm run dev
```

## 功能要点

- 文档切分（RecursiveCharacterTextSplitter，chunk 500 / overlap 80）与批量向量化入库
- Milvus Top-K 余弦检索 + 相似度阈值过滤，低相关片段不进入上下文
- 严格系统提示词：仅依据检索资料回答、按编号引用、资料不足则拒答
- SSE 事件流（sources / token / done / error），前端手动解析并展示参考来源
