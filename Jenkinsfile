
pipeline {
    agent any

    environment {
        IMAGE_NAME = 'banking-api'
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
    }
}
