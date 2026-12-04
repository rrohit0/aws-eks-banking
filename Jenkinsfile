
pipeline {
    agent any

    environment {
        IMAGE_NAME = 'banking-api'
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Source code checked out from GitHub'
            }
        }

        stage('Verify Application') {
            steps {
                echo 'Verifying Banking API files'

                sh 'ls -la app'
                sh 'test -f app/app.py'
                sh 'test -f app/requirements.txt'
                sh 'test -f app/Dockerfile'
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Banking API Docker image'

                sh 'docker build -t ${IMAGE_NAME}:${BUILD_NUMBER} ./app'
                sh 'docker images ${IMAGE_NAME}'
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
                              ${IMAGE_NAME}:${BUILD_NUMBER}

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
