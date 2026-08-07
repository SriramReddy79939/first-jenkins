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
                    sh '''
                    sshpass -p "$SSH_PASS" ssh \
                        -o StrictHostKeyChecking=no \
                        "$SSH_USER@10.243.161.73" \
                        "cd /home/sriram/first-jenkins-deploy && \
                         git pull origin main && \
                         uv sync && \
                         pkill -f 'uv run main.py' || true && \
                         nohup uv run main.py > app.log 2>&1 &"
                    '''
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
