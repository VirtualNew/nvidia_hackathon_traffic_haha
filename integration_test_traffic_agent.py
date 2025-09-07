#!/usr/bin/env python3
"""
Integration test for the traffic agent tool using the NAT framework
"""

import asyncio
import sys
import os

# Add the NeMo Agent Toolkit to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'NeMo-Agent-Toolkit'))


async def integration_test_traffic_agent():
    """Integration test for the traffic agent tool"""
    print("Integration Testing Traffic Agent Tool")
    print("=" * 40)
    
    try:
        # Import required modules
        from nat.cli.type_registry import GlobalTypeRegistry
        from nat.tool.traffic_agent import TrafficAgentToolConfig
        
        # Ensure plugins are loaded
        from nat.runtime.loader import discover_and_register_plugins
        from nat.runtime.loader import PluginTypes
        discover_and_register_plugins(PluginTypes.CONFIG_OBJECT)
        
        # Get the registry
        registry = GlobalTypeRegistry.get()
        
        # Check if our tool is registered
        try:
            tool_registration = registry.get_function(TrafficAgentToolConfig)
            print("✓ Traffic agent tool is properly registered")
            print(f"  Tool type: {tool_registration.config_type}")
            print(f"  Build function: {tool_registration.build_fn}")
        except KeyError:
            print("✗ Traffic agent tool is not registered")
            print("Make sure the tool is imported and registered correctly")
            return
        
        print("\nIntegration test completed successfully!")
        print("The traffic agent tool is ready to be used in workflows.")
        
    except Exception as e:
        print(f"Error during integration test: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(integration_test_traffic_agent())