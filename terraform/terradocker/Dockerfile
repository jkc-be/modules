# from https://github.com/zenika-open-source/terraform-aws-cli

# Setup build arguments
ARG AWS_CLI_VERSION
ARG TERRAFORM_VERSION
ARG DEBIAN_VERSION=bookworm-slim
ARG DEBIAN_FRONTEND=noninteractive

# Declare AWS environment variables
ARG AWS_ACCESS_KEY_ID
ARG AWS_SECRET_ACCESS_KEY
ARG AWS_DEFAULT_REGION
ARG AWS_SESSION_TOKEN

# Download Terraform binary
FROM debian:${DEBIAN_VERSION} as terraform
ARG TERRAFORM_VERSION
RUN apt-get update
RUN apt-get install --no-install-recommends -y ca-certificates
RUN apt-get install --no-install-recommends -y curl
RUN apt-get install --no-install-recommends -y unzip
WORKDIR /workspace
RUN curl --silent --show-error --fail --location "https://releases.hashicorp.com/terraform/${TERRAFORM_VERSION}/terraform_${TERRAFORM_VERSION}_linux_amd64.zip" --output terraform.zip
RUN unzip -j terraform.zip

# Install AWS CLI version 2
FROM debian:${DEBIAN_VERSION} as aws-cli
ARG AWS_CLI_VERSION
RUN apt-get update
RUN apt-get install -y --no-install-recommends ca-certificates
RUN apt-get install -y --no-install-recommends curl
RUN apt-get install -y --no-install-recommends unzip
RUN apt-get install -y --no-install-recommends git
RUN apt-get install -y --no-install-recommends jq
WORKDIR /workspace
RUN curl --show-error --fail --location "https://awscli.amazonaws.com/awscli-exe-linux-x86_64-${AWS_CLI_VERSION}.zip" --output awscliv2.zip
RUN unzip -u awscliv2.zip
RUN ./aws/install --install-dir /usr/local/aws-cli --bin-dir /usr/local/bin

# Build final image
FROM debian:${DEBIAN_VERSION} as build
LABEL maintainer="bgauduch@github"

# Redefine ARGs in this stage to use them as ENV
ARG AWS_CLI_VERSION
ARG TERRAFORM_VERSION
ARG AWS_ACCESS_KEY_ID
ARG AWS_SECRET_ACCESS_KEY
ARG AWS_DEFAULT_REGION
ARG AWS_SESSION_TOKEN

# Set these as environment variables to persist them
ENV AWS_CLI_VERSION=${AWS_CLI_VERSION}
ENV TERRAFORM_VERSION=${TERRAFORM_VERSION}
ENV AWS_ACCESS_KEY_ID=${AWS_ACCESS_KEY_ID}
ENV AWS_SECRET_ACCESS_KEY=${AWS_SECRET_ACCESS_KEY}
ENV AWS_DEFAULT_REGION=${AWS_DEFAULT_REGION}
ENV AWS_SESSION_TOKEN=${AWS_SESSION_TOKEN}

RUN apt-get update \
  && apt-get install -y --no-install-recommends \
    ca-certificates \
    git \
    jq \
    openssh-client \
    make \
  && apt-get clean \
  && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace
COPY --from=terraform /workspace/terraform /usr/local/bin/terraform
COPY --from=aws-cli /usr/local/bin/ /usr/local/bin/
COPY --from=aws-cli /usr/local/aws-cli /usr/local/aws-cli

# important to set the filemode to false
# otherwise terraform will complain when initializing
RUN git config --global core.filemode false

RUN groupadd --gid 1000 tfuser \
  && useradd --gid tfuser --create-home --uid 1000 tfuser \
  && chown -R tfuser:tfuser /workspace

# Copy entry script and set as the entrypoint
COPY entrypoint.sh /usr/local/bin/entrypoint.sh
RUN chmod +x /usr/local/bin/entrypoint.sh

USER tfuser
WORKDIR /home/tfuser

ENTRYPOINT ["entrypoint.sh"]
CMD ["bash"]
