# NVIDIA NeMo Agent Toolkit 黑客松项目

本项目基于 NVIDIA NeMo Agent Toolkit 构建，旨在展示如何扩展和定制 AI Agent 的功能。

## 🚀 快速开始

### 系统要求
- Python 3.11-3.12
- Node.js 18+
- Git

### 一键安装
```bash
chmod +x install.sh
./install.sh
```

### 启动服务
```bash
./start.sh
```

访问地址：
- 前端界面: http://localhost:3000
- API文档: http://localhost:8001/docs

### 停止服务
```bash
./stop.sh
```

## 🧰 功能特性

### 1. 网络搜索
使用 Tavily API 进行实时网络搜索。

### 2. 时间查询
获取当前日期和时间，支持时区设置。

### 3. 交通信息查询 (新增) 🚗
获取实时交通信息和路线规划，支持以下功能：
- 实时交通状况查询
- 智能路线规划
- 出行时间预估

## ⚙️ 配置说明

### API密钥配置
编辑 `configs/hackathon_config.yml` 文件：

```yaml
# Tavily搜索API密钥
export TAVILY_API_KEY=your-tavily-api-key

# 交通API密钥 (如使用真实API)
export TRAFFIC_API_KEY=your-traffic-api-key
```

### 模型配置
支持自定义 OpenAI 兼容 API：

```yaml
llms:
  default_llm:
    _type: openai
    model_name: "Qwen/Qwen3-8B"
    api_key: "your-api-key"
    base_url: "https://api.siliconflow.cn"
```

## 🧪 测试建议

1. 天气查询: '北京今天的天气怎么样，气温是多少？'
2. 公司信息: '帮我介绍一下NVIDIA Agent Intelligence Toolkit'
3. 时间查询: '现在几点了？'
4. 交通查询: '查询从北京到上海的路线和交通状况'

## 📁 项目结构

```
├── NeMo-Agent-Toolkit/     # NVIDIA NeMo Agent Toolkit 核心
├── configs/                # 配置文件
├── external/               # 外部依赖
│   └── aiqtoolkit-opensource-ui/  # 前端界面
├── start.sh                # 启动脚本
├── stop.sh                 # 停止脚本
└── install.sh              # 安装脚本
```

## 🛠️ 开发指南

### 添加新工具
1. 在 `NeMo-Agent-Toolkit/src/nat/tool/` 目录下创建新工具文件
2. 使用 `@register_function` 装饰器注册工具
3. 在 `configs/hackathon_config.yml` 中添加工具配置
4. 在 `install.sh` 中添加必要的依赖

### 交通代理工具
交通代理工具已集成到系统中，支持以下功能：
- 实时交通信息查询
- 智能路线规划

工具实现文件：
- `NeMo-Agent-Toolkit/src/nat/tool/traffic_agent.py` (NAT工具)
- `traffic_mcp_server.py` (独立MCP服务器)

## 📚 参考资料

- [NVIDIA NeMo Agent Toolkit](https://github.com/NVIDIA/NeMo-Agent-Toolkit)
- [Model Context Protocol](https://modelcontextprotocol.io/)
