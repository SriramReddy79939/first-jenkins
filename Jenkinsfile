pipeline {
    agent any

    environment {
        SERVER_IP = "10.243.161.73"
        APP_DIR = "/home/sriram/first-jenkins-deploy"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Deploy') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'server-creds',
                        usernameVariable: 'SSH_USER',
                        passwordVariable: 'SSH_PASS'
                    )
                ]) {

                        sh """
                        sshpass -p "$SSH_PASS" ssh \
                            -o StrictHostKeyChecking=no \
                            ${SSH_USER}@${SERVER_IP} << EOF
                        
                        set -e
                        
                        echo "===== Deploying ====="
                        
                        cd ${APP_DIR}
                        
                        pwd
                        ls -la
                        
                        echo "Pulling latest code..."
                        git pull origin main
                        
                        echo "Installing dependencies..."
                        uv sync
                        
                        echo "Stopping existing server..."
                        pkill -f "uv run main.py" || true
                        
                        echo "Starting FastAPI server..."
                        nohup uv run main.py > app.log 2>&1 &
                        
                        echo "Deployment completed."
                        
                        EOF
                        """
                }
            }
        }
    }

    post {
        success {
            echo "Deployment Successful!"
        }

        failure {
            echo "Deployment Failed!"
        }
    }
}
