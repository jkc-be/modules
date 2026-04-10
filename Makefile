# make file to make postgres, airflow or network:
# up, down, build, new, restart
# Define the network name
NETWORK_NAME = common_network
DB_DIR = ./postgres
AIRFLOW_DIR = ./airflow
DBT_DIR = ./dbt
GITLAB_SSH_KEY_PATH =  ~/.ssh/id_ed25519_jkc

network:
	docker network create $(NETWORK_NAME);

ssh-init:
	# Make sure your SSH agent is running and has your key
	eval $(ssh-agent)
	ssh-add $(GITLAB_SSH_KEY_PATH)

build-modules:
	poetry update -C airflow
	poetry update -C postgres
