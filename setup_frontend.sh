#!/bin/bash

echo "🔧 设置前端依赖"
echo "=============="

cd external/aiqtoolkit-opensource-ui

echo "检查node和npm..."
if ! command -v node &> /dev/null; then
    echo "❌ Node.js未安装，请先安装Node.js 18或更高版本"
    exit 1
fi

if ! command -v npm &> /dev/null; then
    echo "❌ npm未安装"
    exit 1
fi

echo "✅ Node.js和npm已安装"
echo "Node版本: $(node --version)"
echo "npm版本: $(npm --version)"

echo "清理现有依赖..."
rm -rf node_modules package-lock.json .next

echo "安装前端依赖..."
npm install

if [ $? -eq 0 ]; then
    echo "✅ 前端依赖安装成功"
else
    echo "❌ 前端依赖安装失败"
    exit 1
fi

echo "验证Next.js安装..."
if npx next --version &> /dev/null; then
    echo "✅ Next.js可用"
else
    echo "❌ Next.js不可用"
    exit 1
fi

echo ""
echo "✅ 前端环境设置完成！"
echo "现在可以运行 ./start.sh 启动服务"