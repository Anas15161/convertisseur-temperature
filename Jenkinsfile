pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
        disableConcurrentBuilds()
    }

    environment {
        VENV           = 'venv'
        IMAGE_NAME     = 'haddouanas16404/convertisseur-temperature'
        TEST_CONTAINER = "test-convertisseur-${env.BUILD_NUMBER}"
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Récupération du code depuis GitHub...'
                checkout scm
                sh 'git log -1 --pretty=format:"Dernier commit : %h par %an - %s%n"'
            }
        }

        stage('Installation') {
            steps {
                sh '''
                    python3 -m venv "$VENV"
                    . "$VENV/bin/activate"
                    pip install --quiet --upgrade pip
                    pip install --quiet -r requirements.txt
                '''
            }
        }

        stage('Tests unitaires') {
            steps {
                sh '''
                    . "$VENV/bin/activate"
                    mkdir -p rapports
                    pytest -v --junitxml=rapports/tests.xml
                '''
            }
            post {
                always {
                    junit allowEmptyResults: true, testResults: 'rapports/tests.xml'
                }
            }
        }

        stage('Build image') {
            steps {
                sh '''
                    PROXY_ARGS=""
                    DOCKER_HTTP_PROXY=$(docker info --format '{{.HTTPProxy}}' 2>/dev/null || true)
                    if [ -n "$DOCKER_HTTP_PROXY" ]; then
                        case "$DOCKER_HTTP_PROXY" in
                            http://*|https://*) ;;
                            *) DOCKER_HTTP_PROXY="http://$DOCKER_HTTP_PROXY" ;;
                        esac
                        PROXY_ARGS="--build-arg http_proxy=$DOCKER_HTTP_PROXY --build-arg https_proxy=$DOCKER_HTTP_PROXY"
                    fi
                    docker build $PROXY_ARGS -t "$IMAGE_NAME:$BUILD_NUMBER" -t "$IMAGE_NAME:latest" .
                '''
            }
        }

        stage("Test de l'image") {
            steps {
                sh '''
                    docker run -d --name "$TEST_CONTAINER" "$IMAGE_NAME:$BUILD_NUMBER"
                    for i in $(seq 1 30); do
                        if docker exec "$TEST_CONTAINER" python -c "import urllib.request; urllib.request.urlopen('http://localhost:8501/_stcore/health')" 2>/dev/null; then
                            echo "Application prête dans le conteneur $TEST_CONTAINER"
                            exit 0
                        fi
                        sleep 2
                    done
                    echo "Le conteneur $TEST_CONTAINER ne répond pas :"
                    docker logs "$TEST_CONTAINER" || true
                    exit 1
                '''
            }
            post {
                always {
                    sh 'docker rm -f "$TEST_CONTAINER" 2>/dev/null || true'
                }
            }
        }

        stage('Push Docker Hub') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub', usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
                    sh '''
                        echo "$DOCKER_PASS" | docker login -u "$DOCKER_USER" --password-stdin
                        docker push "$IMAGE_NAME:$BUILD_NUMBER"
                        docker push "$IMAGE_NAME:latest"
                    '''
                }
            }
        }
    }

    post {
        always {
            sh 'docker logout || true'
        }
        success {
            echo "Pipeline réussi ! Image publiée : ${IMAGE_NAME}:${BUILD_NUMBER} et ${IMAGE_NAME}:latest"
        }
        failure {
            echo 'Pipeline en échec : vérifiez les logs du stage en rouge.'
        }
    }
}
