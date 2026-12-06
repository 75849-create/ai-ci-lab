
pipeline {
    agent any

    environment {
        PYTHON = 'C:\\Users\\LENOVO\\AppData\\Local\\Programs\\Python\\Python312\\python.exe'
    }

    stages {
        stage('Install') {
            steps {
                bat '"%PYTHON%" -m venv .venv'
                bat '.venv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }

        stage('Risk Score') {
            steps {
                bat '''
                    git fetch origin main:refs/remotes/origin/main
                    if errorlevel 1 exit /b 1
                    .venv\\Scripts\\python.exe ml/generate_history.py
                    if errorlevel 1 exit /b 1
                    .venv\\Scripts\\python.exe ml/train.py
                    if errorlevel 1 exit /b 1
                    .venv\\Scripts\\python.exe ml/predict_risk.py origin/main
                    if errorlevel 1 exit /b 1
                    .venv\\Scripts\\python.exe ml/flaky.py
                    if errorlevel 1 exit /b 1
                '''
                script {
                    env.RISK = readFile('risk_level.txt').trim()
                }
            }
        }

        stage('Checks') {
            parallel {
                stage('Lint') {
                    steps {
                        bat '.venv\\Scripts\\python.exe -m flake8 app tests ml perf --max-line-length 100'
                    }
                }

                stage('Tests') {
                    steps {
                        bat '''
                            if "%RISK%"=="LOW" (
                                .venv\\Scripts\\python.exe -m pytest tests -m core -v
                            ) else (
                                .venv\\Scripts\\python.exe -m pytest tests -v
                            )
                        '''
                    }
                }
            }
        }

        stage('Performance Gate') {
            when {
                expression { return env.CHANGE_ID != null }
            }
            steps {
                bat '''
                    git checkout origin/main -- app
                    if errorlevel 1 exit /b 1
                    .venv\\Scripts\\python.exe -m perf.measure perf/baseline.json
                    if errorlevel 1 exit /b 1
                    git checkout HEAD -- app
                    if errorlevel 1 exit /b 1
                    .venv\\Scripts\\python.exe -m perf.measure perf/current.json
                    if errorlevel 1 exit /b 1
                    .venv\\Scripts\\python.exe perf/perf_gate.py
                '''
            }
        }
    }

    post {
        failure {
            echo 'Build failed; risk report and quarantine list follow.'
            bat 'if exist risk_comment.md type risk_comment.md'
            bat 'if exist quarantine.txt type quarantine.txt'
        }

        always {
            archiveArtifacts artifacts: 'risk_comment.md,quarantine.txt', allowEmptyArchive: true
        }
    }
}
