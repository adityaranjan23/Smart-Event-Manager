pipeline {
    agent any
    
    environment {
        // This links to your Docker Hub repository
        DOCKER_IMAGE = 'arbaditya23/eventportal'
        // This matches the ID of the credentials we just made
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

        // --- NEW: AUTOMATED TESTING STAGE ---
        stage('Run Basic Test') {
            steps {
                script {
                    echo "Running automated Pytest inside the container..."
                    // Spins up a temporary container to test the Python code, then deletes the container
                    sh "docker run --rm ${DOCKER_IMAGE}:latest pytest test_app.py"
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

        // --- NEW: VERIFY AND ROLLBACK STAGE ---
        stage('Verify & Rollback') {
            steps {
                script {
                    echo "Verifying deployment status..."
                    try {
                        // Wait up to 2 minutes to ensure the pods start correctly
                        sh "kubectl rollout status deployment/eventportal-deployment --timeout=120s"
                        echo "Deployment successful!"
                    } catch (Exception e) {
                        // If the pods crash, this catch block automatically rolls back to the previous working version
                        echo "Deployment failed! Initiating automated rollback..."
                        sh "kubectl rollout undo deployment/eventportal-deployment"
                        error("Pipeline failed due to deployment issue. Rollback completed successfully.")
                    }
                }
            }
        }
    }
}