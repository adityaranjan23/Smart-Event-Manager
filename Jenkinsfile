pipeline {
    agent any
    
    environment {
        // This links to your Docker Hub repository
        DOCKER_IMAGE = 'arbaditya23/eventportal'
        // This matches the ID of the credentials we just made in Step 1
        DOCKER_CREDENTIALS_ID = 'docker-hub-credentials'
    }
    
    stages {
        stage('Checkout Code') {
            steps {
                // Pulls the latest code from GitHub
                checkout scm
            }
        }
        
        stage('Build Docker Image') {
            steps {
                script {
                    echo "Building the Docker image..."
                    // Builds the image and tags it with the Jenkins build number
                    sh "docker build -t ${DOCKER_IMAGE}:${env.BUILD_NUMBER} -t ${DOCKER_IMAGE}:latest ."
                }
            }
        }
        
        stage('Push to Docker Hub') {
            steps {
                script {
                    echo "Authenticating and pushing image to Docker Hub..."
                    withCredentials([usernamePassword(credentialsId: "${DOCKER_CREDENTIALS_ID}", passwordVariable: 'DOCKER_PASSWORD', usernameVariable: 'DOCKER_USERNAME')]) {
                        sh "echo \$DOCKER_PASSWORD | docker login -u \$DOCKER_USERNAME --password-stdin"
                        sh "docker push ${DOCKER_IMAGE}:${env.BUILD_NUMBER}"
                        sh "docker push ${DOCKER_IMAGE}:latest"
                    }
                }
            }
        }
        
        stage('Deploy to Kubernetes') {
            steps {
                script {
                    echo "Deploying new version to Kubernetes..."
                    // Automatically updates the Kubernetes deployment with zero downtime
                    sh "kubectl set image deployment/eventportal-deployment eventportal=${DOCKER_IMAGE}:${env.BUILD_NUMBER}"
                }
            }
        }
    }
}