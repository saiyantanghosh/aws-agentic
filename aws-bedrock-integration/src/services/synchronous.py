from ..models import ModelRequest
from ..adapters import SynchronousAdapter
from ..mappers import to_model_request
class SynchronizationProcessor:

    def __init__(self, adapter:SynchronousAdapter):
        self.adapter = adapter

    def process(self, prompt_text):
          request: ModelRequest = to_model_request(prompt_text=prompt_text)
          return self.adapter.invoke_model(request)
