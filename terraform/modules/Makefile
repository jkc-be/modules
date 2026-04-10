# terradocker child

# path (relative or full) to terradocker directory
TERRA_DOCKER := ../terradocker

# default configuration
AWS_CLI_VERSION = 2.2.45
TERRAFORM_VERSION = 1.5.5
AWS_DEFAULT_REGION = us-east-1

PROJECT_DIR := $(PWD)
DOCKERFILE_FILE ?= $(TERRA_DOCKER)/Dockerfile  # Default to TERRA_DOCKER, but can be overridden

# quick fix for entrypoint.sh
.PHONY: copy_entrypoint
copy_entrypoint:
	@echo "Copying entrypoint.sh to $(PROJECT_DIR)"
	cp $(TERRA_DOCKER)/entrypoint.sh $(PROJECT_DIR)

.PHONY: clean_entrypoint
clean_entrypoint:
	@echo "Removing entrypoint.sh from $(PROJECT_DIR)"
	rm $(PROJECT_DIR)/entrypoint.sh

.PHONY: build
build: copy_entrypoint
	@echo "Building Docker image from directory $(PROJECT_DIR)"
	@echo "AWS CLI version: $(AWS_CLI_VERSION)"
	@echo "Terraform version: $(TERRAFORM_VERSION)"
	@echo "Dockerfile directory: $(DOCKERFILE_DIR)"
	@echo "---------------------------------"
	docker build --build-arg AWS_CLI_VERSION=$(AWS_CLI_VERSION) \
	             --build-arg TERRAFORM_VERSION=$(TERRAFORM_VERSION) \
	             --build-arg TERRA_DOCKER=$(TERRA_DOCKER) \
				 -t terraform_state:latest -f $(DOCKERFILE_FILE) $(PROJECT_DIR)

.PHONY: run_it
run_it: build
	$(MAKE) -f $(TERRA_DOCKER)/Makefile run_it

.PHONY: terraform_init
terraform_init: build
	$(MAKE) -f $(TERRA_DOCKER)/Makefile terraform_init_backend

.PHONY: terraform_plan
terraform_plan: build
	$(MAKE) -f $(TERRA_DOCKER)/Makefile terraform_plan

.PHONY: terraform_apply
terraform_apply: build
	$(MAKE) -f $(TERRA_DOCKER)/Makefile terraform_apply

.PHONY: terraform_destroy
terraform_destroy: build
	$(MAKE) -f $(TERRA_DOCKER)/Makefile terraform_destroy

.PHONY: clean
clean:
	$(MAKE) -f $(TERRA_DOCKER)/Makefile clean
	make clean_entrypoint