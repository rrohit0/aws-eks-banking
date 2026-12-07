FROM jenkins/jenkins:lts-jdk21

USER root

# Force HTTPS and disable HTTP pipelining to avoid repository proxy errors
RUN sed -i 's|http://deb.debian.org|https://deb.debian.org|g' /etc/apt/sources.list.d/debian.sources && \
    apt-get -o Acquire::http::Pipeline-Depth=0 update && \
    apt-get -o Acquire::http::Pipeline-Depth=0 install -y \
        docker.io \
        awscli \
        curl \
        ca-certificates && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Install kubectl v1.37.1 and verify its checksum
ARG KUBECTL_VERSION=v1.37.1

RUN curl -fsSLO "https://dl.k8s.io/release/${KUBECTL_VERSION}/bin/linux/amd64/kubectl" && \
    curl -fsSLO "https://dl.k8s.io/release/${KUBECTL_VERSION}/bin/linux/amd64/kubectl.sha256" && \
    echo "$(cat kubectl.sha256)  kubectl" | sha256sum --check && \
    install -o root -g root -m 0755 kubectl /usr/local/bin/kubectl && \
    rm -f kubectl kubectl.sha256

# Allow Jenkins to access the Docker socket (GID 0)
RUN usermod -aG root jenkins

USER jenkins