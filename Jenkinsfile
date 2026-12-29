pipeline {
  agent any
  options {
    timestamps()
    timeout(time: 10, unit: 'MINUTES')
  }
  environment {
    // 'mongo' es el servicio de MongoDB en la red de Docker de Jenkins
    MONGODB_URI     = 'mongodb://mongo:27017'
    MONGODB_DESTINO = 'local'
    MONGODB_NAME    = 'biblioteca27_ci'
  }
  stages {
    stage('Checkout') {
      steps { checkout scm }
    }
    stage('Install') {
      steps {
        sh 'python3 -m venv myenv'
        sh '. myenv/bin/activate && pip install -q -r requirements.txt'
      }
    }
    stage('Conexion') {
      steps { sh '. myenv/bin/activate && python notebook/connect.py' }
    }
    stage('CRUD') {
      steps {
        sh '''
          . myenv/bin/activate
          python notebook/inserts.py --reiniciar
          python notebook/reads.py
          python notebook/updates.py
          python notebook/deletes.py
        '''
      }
    }
    stage('Consultas, indices y agregaciones') {
      steps {
        sh '''
          . myenv/bin/activate
          python notebook/advanced_queries.py
          python notebook/indexes_and_perf.py
          python notebook/aggregation_examples.py
        '''
      }
    }
    stage('Run tests') {
      steps { sh '. myenv/bin/activate && pytest -v --junitxml=reportes/pytest.xml' }
    }
  }
  post {
    always { junit allowEmptyResults: true, testResults: 'reportes/pytest.xml' }
  }
}
