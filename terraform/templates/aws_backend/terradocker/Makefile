# terradocker parent

AWS_CLI_VERSION = 2.2.45
TERRAFORM_VERSION = 1.5.5
AWS_DEFAULT_REGION ?= $(SERVICE_NAME)
PROJECT_DIR ?= $(PWD)
DOCKERFILE_DIR = $(PWD)

.PHONY: build
build:
	@echo "Building Docker image from PROJECT_DIR: $(PROJECT_DIR)"
	@echo "AWS CLI version: $(AWS_CLI_VERSION)"
	@echo "Terraform version: $(TERRAFORM_VERSION)"
	@echo "Dockerfile directory: $(DOCKERFILE_DIR)"
	@echo "---------------------------------"
	docker build --build-arg AWS_CLI_VERSION=$(AWS_CLI_VERSION) \
	             --build-arg TERRAFORM_VERSION=$(TERRAFORM_VERSION) \
				 -t $(SERVICE_NAME):latest -f $(DOCKERFILE_DIR)/Dockerfile $(PROJECT_DIR)

.PHONY: run_it
run_it:
	@echo "Running Docker container using $(PROJECT_DIR) as working directory"
	docker run --name $(SERVICE_NAME) --rm -it \
	           -v "$(PROJECT_DIR):/app" -w "/app" \
	           -e AWS_ACCESS_KEY_ID=$$AWS_ACCESS_KEY_ID \
	           -e AWS_SECRET_ACCESS_KEY=$$AWS_SECRET_ACCESS_KEY \
	           -e AWS_DEFAULT_REGION=$$AWS_DEFAULT_REGION \
	           -e AWS_SESSION_TOKEN=$$AWS_SESSION_TOKEN \
	           $(SERVICE_NAME):latest

# Terraform commands
.PHONY: terraform_plan terraform_apply terraform_destroy terraform_init terraform_init_backend
terraform_plan:
	@echo "Running Terraform plan and saving output"
	docker run --rm -it \
	           -v "$(PROJECT_DIR):/app" -w "/app" \
	           -e AWS_ACCESS_KEY_ID=$$AWS_ACCESS_KEY_ID \
	           -e AWS_SECRET_ACCESS_KEY=$$AWS_SECRET_ACCESS_KEY \
	           -e AWS_DEFAULT_REGION=$$AWS_DEFAULT_REGION \
	           -e AWS_SESSION_TOKEN=$$AWS_SESSION_TOKEN \
	           $(SERVICE_NAME):latest terraform plan -out=terraform.tfplan
	@echo "To run the plan, type 'make terraform_apply'"

terraform_apply:
	@echo "Running Terraform apply using the generated plan"
	@if [ -f "terraform.tfplan" ]; then \
		docker run --rm -it \
	           -v "$(PROJECT_DIR):/app" -w "/app" \
	           -e AWS_ACCESS_KEY_ID=$$AWS_ACCESS_KEY_ID \
	           -e AWS_SECRET_ACCESS_KEY=$$AWS_SECRET_ACCESS_KEY \
	           -e AWS_DEFAULT_REGION=$$AWS_DEFAULT_REGION \
	           -e AWS_SESSION_TOKEN=$$AWS_SESSION_TOKEN \
	           $(SERVICE_NAME):latest terraform apply "terraform.tfplan"; \
	else \
		echo "No plan file found. Run 'make terraform_plan' first."; \
	fi

terraform_destroy:
	@echo "Running Terraform destroy"
	docker run --rm -it \
	           -v "$(PROJECT_DIR):/app" -w "/app" \
	           -e AWS_ACCESS_KEY_ID=$$AWS_ACCESS_KEY_ID \
	           -e AWS_SECRET_ACCESS_KEY=$$AWS_SECRET_ACCESS_KEY \
	           -e AWS_DEFAULT_REGION=$$AWS_DEFAULT_REGION \
	           -e AWS_SESSION_TOKEN=$$AWS_SESSION_TOKEN \
	           $(SERVICE_NAME):latest terraform destroy
	@echo "Cleaning up Terraform files"
	@echo "This will destroy all resources created by Terraform"
	@echo "If you are sure, type 'yes' to continue"
	@read -p "Are you sure? (yes/no) " REPLY; \
	if [ "$$REPLY" = "yes" ]; then \
	    make clean; \
	else \
	    echo "Destroy canceled."; \
	fi

terraform_init:
	@echo "Initializing Terraform"
	docker run --rm -it \
	           -v "$(PROJECT_DIR):/app" -w "/app" \
	           $(SERVICE_NAME):latest terraform init

terraform_init_backend:
	@echo "Initializing Terraform with backend"
	docker run --rm -it \
	           -v "$(PROJECT_DIR):/app" -w "/app" \
			   -e AWS_ACCESS_KEY_ID=$$AWS_ACCESS_KEY_ID \
	           -e AWS_SECRET_ACCESS_KEY=$$AWS_SECRET_ACCESS_KEY \
	           -e AWS_DEFAULT_REGION=$$AWS_DEFAULT_REGION \
	           -e AWS_SESSION_TOKEN=$$AWS_SESSION_TOKEN \
	           $(SERVICE_NAME):latest terraform init -backend-config="backend.tfvars"

.PHONY: clean
clean:
	rm -rf .terraform
	rm -f terraform.tfstate
	rm -f terraform.tfstate.backup
	rm -f .terraform.lock.hcl
	rm -f terraform.tfplan
