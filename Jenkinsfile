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
              REGISTRY=$(aws sts get-caller-identity --query Account --output text).dkr.ecr.ap-south-1.amazonaws.com
              IMAGE=$REGISTRY/hello-python:$(git rev-parse --short HEAD)
              sudo docker build -t hello-python:latest -t $IMAGE .
              sudo docker run --rm -e SECRET_KEY=test $IMAGE python -m unittest -v test_app
              aws ecr get-login-password --region ap-south-1 | sudo docker login --username AWS --password-stdin $REGISTRY
              sudo docker push $IMAGE
              sudo docker pull $IMAGE
              sudo docker rm -f hello || true
              sudo docker run -d --network appnet --env-file /home/ec2-user/db.env --restart unless-stopped --name hello $IMAGE
            '
          '''
        }
      }
    }
  }
}
