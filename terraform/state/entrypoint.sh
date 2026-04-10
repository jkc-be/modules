#!/bin/bash
# Configure AWS CLI only if AWS_ACCESS_KEY_ID is provided
# e.g. we can skip this step when calling terraform init
if [ -n "$AWS_ACCESS_KEY_ID" ]; then
  aws configure set aws_access_key_id $AWS_ACCESS_KEY_ID
  aws configure set aws_secret_access_key $AWS_SECRET_ACCESS_KEY
  aws configure set default.region $AWS_DEFAULT_REGION

  if [ -n "$AWS_SESSION_TOKEN" ]; then
    aws configure set aws_session_token $AWS_SESSION_TOKEN
  fi
fi

# Execute the passed command
exec "$@"
