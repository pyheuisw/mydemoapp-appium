pipeline {
   agent any
   triggers {
       cron('0 15 * * 1-5')
   }
   stages {
       stage('1. 윈도우 환경 확인') {
           steps {
               bat 'python --version'
               bat 'adb devices'
           }
       }
       stage('2. 가상환경 준비') {
           steps {
               bat '''
               if not exist .venv (
                   python -m venv .venv
               )
               call .venv\\Scripts\\activate.bat
               pip install -r requirements.txt
               '''
           }
       }
       stage('3. Appium 테스트 실행') {
           steps {
               bat '''
               call .venv\\Scripts\\activate.bat
               pytest -v --alluredir=reports/allure-results
               '''
           }
       }
   }
   post {
       always {
           allure([
               includeProperties: false,
               jdk: '',
               results: [[path: 'reports/allure-results']]
           ])
       }
   }
}