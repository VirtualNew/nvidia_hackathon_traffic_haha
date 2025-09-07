#!/usr/bin/env python3
"""
Test script to verify traffic agent functionality
"""

import asyncio
import sys
import os

# Add the NeMo-Agent-Toolkit to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'NeMo-Agent-Toolkit'))

from nat.test.tool_test_runner import ToolTestRunner, MockBuilder
from nat.tool.traffic_agent import TrafficAgentToolConfig


async def test_traffic_agent():
    """Test the traffic agent functionality"""
    print("Testing Traffic Agent functionality...")
    
    runner = ToolTestRunner()
    
    try:
        # Test traffic information function
        print("\n1. Testing traffic information function...")
        result = await runner.test_tool(
            config_type=TrafficAgentToolConfig,
            config_params={},
            input_data={"location": "北京", "departure_time": "now"}
        )
        print(f"   Result: {result}")
        
        # Test route planning function
        print("\n2. Testing route planning function...")
        result = await runner.test_tool(
            config_type=TrafficAgentToolConfig,
            config_params={},
            input_data={"origin": "北京", "destination": "上海", "departure_time": "now"}
        )
        print(f"   Result: {result}")
        
        print("\n✅ All tests passed!")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(test_traffic_agent())