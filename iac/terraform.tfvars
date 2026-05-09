project_name     = "bedrock-integration"
aws_region       = "us-east-1"

bedrock_model_id = "amazon.nova-pro-v1:0"

lambda_runtime   = "python3.13"
lambda_handler   = "src.lambda_handler.lambda_handler"

path_module  = "../../aws-bedrock-integration/package"