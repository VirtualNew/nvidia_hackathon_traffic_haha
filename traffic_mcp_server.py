#!/usr/bin/env python3
"""
Traffic MCP服务器
按照NVIDIA官方MCP架构实现交通信息查询工具
"""

import asyncio
import json
import logging
from typing import Any, Dict, List, Optional

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import (
    CallToolRequest,
    CallToolResult,
    ListToolsRequest,
    ListToolsResult,
    Tool,
    TextContent,
)

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 交通API配置
TRAFFIC_API_KEY = "Your API Key"

class TrafficMCPServer:
    """Traffic MCP服务器类"""
    
    def __init__(self):
        self.server = Server("traffic-agent")
        self.setup_handlers()
    
    def setup_handlers(self):
        """设置MCP处理器"""
        
        @self.server.list_tools()
        async def list_tools() -> List[Tool]:
            """列出可用的工具"""
            return [
                Tool(
                    name="traffic_info",
                    description="Get real-time traffic information for a specific location",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The location to get traffic information for"
                            },
                            "departure_time": {
                                "type": "string",
                                "description": "Departure time, either 'now' or a timestamp",
                                "default": "now"
                            }
                        },
                        "required": ["location"]
                    }
                ),
                Tool(
                    name="route_info",
                    description="Get route information between two locations with traffic data",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "origin": {
                                "type": "string",
                                "description": "Starting location"
                            },
                            "destination": {
                                "type": "string",
                                "description": "Ending location"
                            },
                            "departure_time": {
                                "type": "string",
                                "description": "Departure time, either 'now' or a timestamp",
                                "default": "now"
                            }
                        },
                        "required": ["origin", "destination"]
                    }
                )
            ]
        
        @self.server.call_tool()
        async def call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
            """调用工具"""
            try:
                if name == "traffic_info":
                    return await self._get_traffic_info(arguments)
                elif name == "route_info":
                    return await self._get_route_info(arguments)
                else:
                    raise ValueError(f"Unknown tool: {name}")
            except Exception as e:
                logger.error(f"Tool call failed: {e}")
                return [TextContent(type="text", text=f"Error: {str(e)}")]
    
    async def _get_traffic_info(self, arguments: Dict[str, Any]) -> List[TextContent]:
        """获取交通信息"""
        location = arguments.get("location", "")
        departure_time = arguments.get("departure_time", "now")
        
        if not location:
            return [TextContent(type="text", text="Error: Location is required")]
        
        try:
            logger.info(f"Executing traffic info query for: {location}")
            
            # 模拟交通数据
            result = {
                "location": location,
                "departure_time": departure_time,
                "current_traffic_conditions": "moderate",
                "estimated_travel_time": "25 minutes",
                "delay": "5 minutes",
                "incidents": [
                    {
                        "type": "construction",
                        "location": "Main St between 1st Ave and 2nd Ave",
                        "severity": "minor",
                        "description": "Road construction causing minor delays"
                    }
                ]
            }
            
            return [TextContent(type="text", text=json.dumps(result, ensure_ascii=False, indent=2))]
            
        except Exception as e:
            logger.error(f"Traffic info query failed: {e}")
            return [TextContent(type="text", text=f"Traffic info query failed: {str(e)}")]
    
    async def _get_route_info(self, arguments: Dict[str, Any]) -> List[TextContent]:
        """获取路线信息"""
        origin = arguments.get("origin", "")
        destination = arguments.get("destination", "")
        departure_time = arguments.get("departure_time", "now")
        
        if not origin or not destination:
            return [TextContent(type="text", text="Error: Both origin and destination are required")]
        
        try:
            logger.info(f"Executing route info query from {origin} to {destination}")
            
            # 模拟路线数据
            result = {
                "origin": origin,
                "destination": destination,
                "departure_time": departure_time,
                "distance": "12.5 miles",
                "estimated_duration": "30 minutes",
                "current_duration": "35 minutes",  # With traffic
                "delay": "5 minutes",
                "routes": [
                    {
                        "name": "I-80 W",
                        "distance": "10.2 miles",
                        "duration": "20 minutes"
                    },
                    {
                        "name": "US-101 S",
                        "distance": "12.5 miles",
                        "duration": "30 minutes"
                    }
                ]
            }
            
            return [TextContent(type="text", text=json.dumps(result, ensure_ascii=False, indent=2))]
            
        except Exception as e:
            logger.error(f"Route info query failed: {e}")
            return [TextContent(type="text", text=f"Route info query failed: {str(e)}")]
    
    async def run(self):
        """运行MCP服务器"""
        logger.info("Starting Traffic MCP Server...")
        async with stdio_server() as (read_stream, write_stream):
            await self.server.run(
                read_stream,
                write_stream,
                self.server.create_initialization_options()
            )

async def main():
    """主函数"""
    server = TrafficMCPServer()
    await server.run()

if __name__ == "__main__":
    asyncio.run(main())