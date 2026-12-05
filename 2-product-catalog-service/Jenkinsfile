@Library('jenkins-shared-library@main') _

buildAndDeployService(
  serviceName: 'product-catalog',
  ecrRepo: 'ecommerce-product-catalog',
  helmValuesFile: '5-gitops-infra-and-helm/helm-charts/ecommerce-microservice-chart/values-catalog.yaml',
  awsRegion: 'ap-south-1',
  testCommand: 'python3 -m py_compile app/main.py',
  sonarProjectKey: 'ecommerce-product-catalog-service',
  gitopsRepoUrl: 'github.com/Praveen230389/5-gitops-infra-and-helm.git'
)
