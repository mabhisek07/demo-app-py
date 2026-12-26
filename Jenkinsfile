pipeline {
  agent any
  environment { HOST = '13.206.63.20' }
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
              sudo docker run --rm -e SECRET_KEY=test hello-python:latest python -m unittest -v test_app
              sudo docker rm -f hello || true
              sudo docker run -d -p 80:5000 --network appnet --env-file /home/ec2-user/db.env --restart unless-stopped --name hello hello-python:latest
            '
          '''
        }
      }
    }
  }
}
