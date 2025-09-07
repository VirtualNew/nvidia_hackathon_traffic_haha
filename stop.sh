#!/bin/bash

echo "🛑 停止 NVIDIA NeMo Agent Toolkit AI对话机器人"
echo "=============================================="

# 停止后端服务
if [ -f .backend.pid ]; then
    BACKEND_PID=$(cat .backend.pid)
    if ps -p $BACKEND_PID > /dev/null; then
        echo "停止后端服务 (PID: $BACKEND_PID)..."
        kill $BACKEND_PID
    fi
    rm -f .backend.pid
fi

# 停止前端服务
if [ -f .frontend.pid ]; then
    FRONTEND_PID=$(cat .frontend.pid)
    if ps -p $FRONTEND_PID > /dev/null; then
        echo "停止前端服务 (PID: $FRONTEND_PID)..."
        kill $FRONTEND_PID
    fi
    rm -f .frontend.pid
fi

# 停止交通MCP服务
if [ -f .traffic_mcp.pid ]; then
    TRAFFIC_MCP_PID=$(cat .traffic_mcp.pid)
    if ps -p $TRAFFIC_MCP_PID > /dev/null; then
        echo "停止交通MCP服务 (PID: $TRAFFIC_MCP_PID)..."        
        kill $TRAFFIC_MCP_PID
    fi
    rm -f .traffic_mcp.pid
fi

# 清理其他相关进程
pkill -f "nat serve" 2>/dev/null || true
pkill -f "next dev" 2>/dev/null || true
pkill -f "traffic_mcp_server.py" 2>/dev/null || true

echo "✅ 所有服务已停止"