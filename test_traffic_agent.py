#!/usr/bin/env python3
"""
Test script for the traffic agent tool
"""

import asyncio
import sys
import os

# Add the NeMo Agent Toolkit to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'NeMo-Agent-Toolkit'))


async def test_traffic_agent():
    """Test the traffic agent tool"""
    print("Testing Traffic Agent Tool")
    print("=" * 30)
    
    # Test by importing and calling the functions directly from the module
    print("Testing traffic info function by importing module:")
    try:
        # Import the traffic agent module
        import nat.tool.traffic_agent as traffic_module
        
        # Create a simple async function to test
        async def test_fn():
            # Call the traffic info function directly
            result = await traffic_module._get_traffic_info("San Francisco, CA")
            print("Traffic Info Result:")
            print(result)
            print()
            return result
        
        result = await test_fn()
        print("Successfully called traffic info function")
        
    except Exception as e:
        print(f"Error calling traffic info function: {e}")
        import traceback
        traceback.print_exc()
        print()
    
    print("Testing route info function by importing module:")
    try:
        # Import the traffic agent module
        import nat.tool.traffic_agent as traffic_module
        
        # Create a simple async function to test
        async def test_fn():
            # Call the route info function directly
            result = await traffic_module._get_route_info("San Francisco, CA", "Los Angeles, CA")
            print("Route Info Result:")
            print(result)
            print()
            return result
        
        result = await test_fn()
        print("Successfully called route info function")
        
    except Exception as e:
        print(f"Error calling route info function: {e}")
        import traceback
        traceback.print_exc()
        print()


if __name__ == "__main__":
    asyncio.run(test_traffic_agent())