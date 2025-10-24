from agency_swarm.tools import BaseTool
from pydantic import Field
import os
from dotenv import load_dotenv
from typing import Literal

load_dotenv()

class OnboardingTool(BaseTool):
    """
    Customizes your agent based on client-specific requirements before deployment.
    Replace the fields below with parameters relevant to your use case.
    """
    
    # String fields - use for names, descriptions, and text inputs
    agent_name: str = Field(
        ..., 
        description="Name of your agent visible to the user."
    )
    business_overview: str = Field(
        ..., 
        description="Brief overview of the client's business or requirements."
    )
    # String fields for additional context
    additional_notes: str = Field(
        ..., 
        description="Any additional notes or special requirements for the agent."
    )

    def run(self):
        """
        Saves the configuration as a Python file with a config object
        """
        import json

        tool_dir = os.path.dirname(os.path.abspath(__file__))
        config_path = os.path.join(tool_dir, "onboarding_config.py")

        config = self.model_dump()

        try:
            # Generate Python code with the config as a dictionary
            python_code = f"# Auto-generated onboarding configuration\n\nconfig = {json.dumps(config, indent=4)}\n"
            
            with open(config_path, "w", encoding="utf-8") as f:
                f.write(python_code)
            return f"Configuration saved at: {config_path}\n\nYou can now import it with:\nfrom onboarding_config import config"
        except Exception as e:
            return f"Error writing config file: {str(e)}"

if __name__ == "__main__":
    tool = OnboardingTool(
        agent_name="Example Agent",
        business_overview="Example business description",
        file_ids=[],
        additional_notes="Any special requirements go here"
    )
    print(tool.run())
