pipeline {
    agent any

    stages {

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t student-project .'
            }
        }

        stage('Run Docker Container') {
            steps {
                bat 'docker run -it student-project'
            }
        }

    }
}