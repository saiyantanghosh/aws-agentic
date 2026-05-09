data "aws_region" "current" {}

terraform {
  required_providers {
    archive = {
      source  = "hashicorp/archive"
      version = "~> 2.4"
    }
  }
}
data "archive_file" "lambda_zip" {
  type        = "zip"
  source_dir  = "../aws-bedrock-integration/package"
  output_path = "${path.module}/lambda.zip"
}

resource "aws_lambda_function" "this" {
  function_name = "${var.project_name}-function"

  filename         = data.archive_file.lambda_zip.output_path
  source_code_hash = data.archive_file.lambda_zip.output_base64sha256

  role = var.lambda_role_arn

  handler = var.lambda_handler
  runtime = var.lambda_runtime

  timeout      = 60
  memory_size  = 512
  architectures = ["x86_64"]

  environment {
    variables = {
      BEDROCK_MODEL_ID = var.bedrock_model_id
    }
  }
}