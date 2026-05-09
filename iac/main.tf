provider "aws" {
  region = var.aws_region
}

###############################################################################
# IAM Module
###############################################################################

module "iam" {
  source = "./modules/iam"

  project_name     = var.project_name
  bedrock_model_id = var.bedrock_model_id
}

###############################################################################
# Lambda Module
###############################################################################

module "lambda" {
  source = "./modules/lambda"

  project_name      = var.project_name
  lambda_role_arn   = module.iam.lambda_role_arn
  lambda_handler    = var.lambda_handler
  lambda_runtime    = var.lambda_runtime
  bedrock_model_id  = var.bedrock_model_id
}
