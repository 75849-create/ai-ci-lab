
pipeline {
    agent any

    stages {
        stage('Install') {
            steps {
                bat 'python -m venv .venv'
                bat 'call .venv\\Scripts\\activate.bat && python -m pip install -r requirements.txt'
            }
        }

        stage('Risk Score') {
            steps {
                bat '''
                    call .venv\\Scripts\\activate.bat
                    git fetch origin main:refs/remotes/origin/main
                    if errorlevel 1 exit /b 1
                    python ml/generate_history.py
                    if errorlevel 1 exit /b 1
                    python ml/train.py
                    if errorlevel 1 exit /b 1
                    python ml/predict_risk.py origin/main
                    if errorlevel 1 exit /b 1
                    python ml/flaky.py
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
                        bat 'call .venv\\Scripts\\activate.bat && flake8 app tests ml perf --max-line-length 100'
                    }
                }

                stage('Tests') {
                    steps {
                        bat '''
                            call .venv\\Scripts\\activate.bat
                            if "%RISK%"=="LOW" (
                                python -m pytest tests -m core -v
                            ) else (
                                python -m pytest tests -v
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
                    call .venv\\Scripts\\activate.bat
                    git checkout origin/main -- app
                    if errorlevel 1 exit /b 1
                    python -m perf.measure perf/baseline.json
                    if errorlevel 1 exit /b 1
                    git checkout HEAD -- app
                    if errorlevel 1 exit /b 1
                    python -m perf.measure perf/current.json
                    if errorlevel 1 exit /b 1
                    python perf/perf_gate.py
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
