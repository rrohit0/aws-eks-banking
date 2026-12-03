pipeline {
    agent any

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

                sh 'docker build -t banking-api:${BUILD_NUMBER} ./app'

                sh 'docker images banking-api'
            }
        }
    }
}