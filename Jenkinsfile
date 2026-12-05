
pipeline {
    agent any

    environment {
        IMAGE_NAME = 'banking-api'
        KUBECONFIG_CREDENTIAL_ID = 'minikube-dev-kubeconfig'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                echo 'Source code checked out from GitHub'
            }
        }

        stage('Verify Application') {
            steps {
                sh '''
                    ls -la app
                    test -f app/app.py
                    test -f app/requirements.txt
                    test -f app/Dockerfile
                '''
            }
        }

        stage('Get Git Commit ID') {
            steps {
                script {
                    env.GIT_COMMIT_SHORT = sh(
                        script: 'git rev-parse --short HEAD',
                        returnStdout: true
                    ).trim()

                    env.IMAGE_TAG = env.GIT_COMMIT_SHORT

                    echo "Git commit: ${env.GIT_COMMIT_SHORT}"
                    echo "Docker image: ${env.IMAGE_NAME}:${env.IMAGE_TAG}"
                }
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build \
                      -t ${IMAGE_NAME}:${BUILD_NUMBER} \
                      -t ${IMAGE_NAME}:${IMAGE_TAG} \
                      ./app

                    docker images ${IMAGE_NAME}
                '''
            }
        }

        stage('Test Application') {
            steps {
                script {
                    try {
                        sh '''
                            docker rm -f banking-api-test || true

                            docker run -d \
                              --name banking-api-test \
                              -p 5002:5000 \
                              ${IMAGE_NAME}:${IMAGE_TAG}

                            sleep 5

                            docker run --rm --network host \
                              curlimages/curl:latest \
                              -f http://127.0.0.1:5002/health

                            docker run --rm --network host \
                              curlimages/curl:latest \
                              -f http://127.0.0.1:5002/api/accounts
                        '''
                    } finally {
                        sh 'docker rm -f banking-api-test || true'
                    }
                }
            }
        }

        stage('Deploy to Minikube Dev') {
            steps {
                withCredentials([
                    file(
                        credentialsId: "${KUBECONFIG_CREDENTIAL_ID}",
                        variable: 'KUBECONFIG_FILE'
                    )
                ]) {
                    sh '''
                        set -eu

                        export KUBECONFIG="$KUBECONFIG_FILE"

                        echo "Checking Kubernetes connectivity..."

                        kubectl get deployments -n dev

                        echo "Checking deployment permission..."

                        kubectl auth can-i patch deployments -n dev

                        echo "Exporting Docker image..."

                        IMAGE_TAR="/tmp/${IMAGE_NAME}-${BUILD_NUMBER}.tar"

                        docker save -o "$IMAGE_TAR" \
                          "${IMAGE_NAME}:${IMAGE_TAG}"

                        echo "Copying image into Minikube..."

                        docker cp "$IMAGE_TAR" \
                          minikube:/root/${IMAGE_NAME}-${BUILD_NUMBER}.tar

                        echo "Importing image into containerd..."

                        docker exec minikube ctr -n k8s.io images import \
                          /root/${IMAGE_NAME}-${BUILD_NUMBER}.tar

                        echo "Verifying imported image..."

                        docker exec minikube crictl images | \
                          grep -F " ${IMAGE_TAG} "

                        echo "Updating Dev deployment..."

                        kubectl set image \
                          deployment/banking-api \
                          banking-api="${IMAGE_NAME}:${IMAGE_TAG}" \
                          -n dev

                        echo "Waiting for rollout..."

                        kubectl rollout status \
                          deployment/banking-api \
                          -n dev \
                          --timeout=180s

                        echo "Final deployment status..."

                        kubectl get deployment banking-api -n dev

                        kubectl get pods -n dev
                    '''
                }
            }
        }
    }

    post {
        always {
            sh '''
                rm -f "/tmp/${IMAGE_NAME}-${BUILD_NUMBER}.tar" || true

                docker exec -u root minikube rm -f \
                  "/root/${IMAGE_NAME}-${BUILD_NUMBER}.tar" || true
            '''
        }

        success {
            echo 'CI/CD pipeline completed successfully!'
        }

        failure {
            echo 'CI/CD pipeline failed. Check the stage logs.'
        }
    }
}
