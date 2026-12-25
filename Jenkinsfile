pipeline {
  agent any
  environment { HOST = '52.66.247.57' }
  stages {
    stage('Deploy to EC2') {
      steps {
        withCredentials([sshUserPrivateKey(credentialsId: 'ec2-key',
            keyFileVariable: 'KEY', usernameVariable: 'USER')]) {
          sh '''
            ssh -i "$KEY" -o StrictHostKeyChecking=accept-new "$USER@$HOST" '
              set -e
              cd demo-app-py
              git pull
              sudo docker build -t hello-python:latest .
              sudo docker rm -f hello || true
             # sudo docker run -d -p 80:5000 --restart unless-stopped --name hello hello-python:latest
              sudo docker run -d -p 80:5000 --network appnet --env-file /home/ec2-user/db.env --restart unless-stopped --name hello hello-python:latest
            '
          '''
        }
      }
    }
  }
}
