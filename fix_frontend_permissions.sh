#!/bin/bash

echo "🔧 修复前端权限问题"
echo "=================="

cd external/aiqtoolkit-opensource-ui

echo "检查node_modules目录..."
if [ ! -d "node_modules" ]; then
    echo "❌ node_modules目录不存在，需要重新安装依赖"
    echo "请运行: npm install"
    exit 1
fi

echo "修复node_modules/.bin目录权限..."
if [ -d "node_modules/.bin" ]; then
    chmod +x node_modules/.bin/* 2>/dev/null || echo "警告: 部分文件权限无法设置"
    echo "✅ 权限修复完成"
else
    echo "❌ node_modules/.bin目录不存在"
    echo "请运行: npm install"
    exit 1
fi

echo ""
echo "✅ 前端权限修复完成！"
echo "现在可以运行 ./start.sh 启动服务"