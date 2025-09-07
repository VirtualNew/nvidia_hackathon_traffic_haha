#!/bin/bash

echo "🚀 启动 NVIDIA NeMo Agent Toolkit AI对话机器人"
echo "=============================================="

# 设置环境变量
export TAVILY_API_KEY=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
export TRAFFIC_API_KEY=your-traffic-api-key

# 检查并激活Python虚拟环境
if [ -f ".venv/bin/activate" ]; then
    source .venv/bin/activate
    echo "✅ Python虚拟环境已激活"
elif [ -f "NeMo-Agent-Toolkit/.venv/bin/activate" ]; then
    source NeMo-Agent-Toolkit/.venv/bin/activate
    echo "✅ Python虚拟环境已激活 (NeMo-Agent-Toolkit)"
else
    echo "⚠️  虚拟环境未找到，使用系统Python"
fi

# 启动交通MCP服务
echo "🚗 启动交通MCP服务..."
python traffic_mcp_server.py &
TRAFFIC_MCP_PID=$!

# 启动后端服务
echo "📡 启动后端服务..."
# 使用nat命令而不是aiq命令（aiq已弃用）
nat serve --config_file configs/hackathon_config.yml --host 0.0.0.0 --port 8001 &
BACKEND_PID=$!

# 等待后端启动
echo "⏳ 等待后端服务启动..."
sleep 10

# 启动前端服务
echo "🎨 启动前端服务..."
cd external/aiqtoolkit-opensource-ui

# 检查node_modules是否存在
if [ ! -d "node_modules" ]; then
    echo "⚠️  node_modules目录不存在，尝试安装依赖..."
    npm install
fi

# 使用npx运行next dev而不是直接调用next二进制文件
echo "启动Next.js开发服务器..."
npx next dev &
FRONTEND_PID=$!

echo ""
echo "✅ 系统启动完成！"
echo ""
echo "🌐 访问地址:"
echo "   前端界面: http://localhost:3000"
echo "   API文档:  http://localhost:8001/docs"
echo ""
echo "📝 测试建议:"
echo "   1. 天气查询: '北京今天的天气怎么样，气温是多少？'"
echo "   2. 公司信息: '帮我介绍一下NVIDIA Agent Intelligence Toolkit'"
echo "   3. 时间查询: '现在几点了？'"
echo "   4. 交通查询: '查询从北京到上海的路线和交通状况'"
echo ""
echo "🛑 停止服务: 按 Ctrl+C 或运行 ./stop.sh"
echo ""

# 保存进程ID到项目根目录
cd ../..
echo $BACKEND_PID > .backend.pid
echo $FRONTEND_PID > .frontend.pid
echo $TRAFFIC_MCP_PID > .traffic_mcp.pid

# 等待用户中断
wait