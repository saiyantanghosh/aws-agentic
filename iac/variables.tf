variable "aws_region" {
  default = "us-east-1"
}

variable "project_name" {
  default = "bedrock-lambda-demo"
}


variable "lambda_handler" {
  default = "src.lambda_handler.lambda_handler"
}

variable "lambda_runtime" {
  default = "python3.13"
}

variable "bedrock_model_id" {
  default = "amazon.nova-lite-v1:0"
}
variable "path_module" {
  default = ""
}
