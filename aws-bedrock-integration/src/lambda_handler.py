from unittest import case

import boto3
import botocore
from botocore.config import Config
from .models import InboundEvent, IntegrationType, ModelRequest
from .services.synchronous import SynchronizationProcessor
from .config import AwsConfig, ConfigLoader
from .adapters import SynchronousAdapter
# configure bedrock client with extended timeouts for long-running operations
bedrock_client = boto3.client('bedrock-runtime'
                              ,region_name="us-east-1",
                                config=Config(
                                    connect_timeout=3600,  # 60 minutes
                                    read_timeout=3600,     # 60 minutes
                                    retries={'max_attempts': 1}
                                )) 

config: AwsConfig = ConfigLoader.load()
synchronous_adapter = SynchronousAdapter(bedrock_client=bedrock_client, config=config)
sync_processor = SynchronizationProcessor(adapter=synchronous_adapter)

def lambda_handler(event, context):
   print(f'event: {event}')
   inbound_event = InboundEvent(**event)
   return process_events(inbound_event)

def process_events(inbound_event: InboundEvent):
    if inbound_event.integrationType == IntegrationType.SYNCHRONOUS:
        return sync_processor.process(inbound_event.prompt)
    elif inbound_event.integrationType == IntegrationType.ASYNCHRONOUS:
        print("Processing asynchronous event")
    elif inbound_event.integrationType == IntegrationType.STREAMING:
        print("Processing streaming event")
    elif inbound_event.integrationType == IntegrationType.CONVERSATIONAL:
        print("Processing conversational event")
    elif inbound_event.integrationType == IntegrationType.WEBSOCKET:
        print("Processing websocket event")
    elif inbound_event.integrationType == IntegrationType.CHUNKED:
        print("Processing chunked event")
    else:
        print("Unknown integration type")