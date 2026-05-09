from pydantic import BaseModel
import os


class AwsConfig(BaseModel):
    region: str
    model_id: str


class ConfigLoader:

    @staticmethod
    def load() -> AwsConfig:
        return AwsConfig(
            region=os.getenv("AWS_REGION", "ap-south-1"),
            model_id=os.getenv("BEDROCK_MODEL_ID", "amazon.nova-lite-v1:0"),
        )