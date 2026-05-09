import json

from .models import ModelRequest
from .config import AwsConfig


class SynchronousAdapter:

    def __init__(self, bedrock_client, config: AwsConfig):
        self.bedrock_client = bedrock_client
        self.config = config

    def invoke_model(self, request: ModelRequest):
        try:
            response = self.bedrock_client.invoke_model(
                modelId=self.config.model_id,
                body=request.model_dump_json(),
                contentType='application/json',
                accept='application/json'
            )

            response_body = json.loads(response['body'].read())
            print(f"Model response: {response_body}")
            return response_body

        except Exception as error:
            print(f"Error invoking model: {error}")
            raise