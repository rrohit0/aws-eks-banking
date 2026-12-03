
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
                sh 'echo Banking API project files verified'
                sh 'ls -la app'
                sh 'test -f app/app.py'
                sh 'test -f app/requirements.txt'
                sh 'test -f app/Dockerfile'
            }
        }
    }
}
