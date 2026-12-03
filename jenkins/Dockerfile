
FROM jenkins/jenkins:lts-jdk21

USER root

RUN apt-get update && \
    apt-get install -y docker.io && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Match the Docker socket's group ID (GID 0)
RUN usermod -aG root jenkins

USER jenkins
