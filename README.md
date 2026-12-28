# Microservice Application - A Test Environment

- This microservice application consists of 3 services: node.js service, python service, java service. 


## Directory structure
- `services/`: the three services
- `packages/`: the internal packages of the three services
- `.github/workflows/`: service CI pipelines
- `automation_process/`: configuration generator scripts + central automation pipeline
- `infrastructure/`: Docker images of the self-hosted GitHub Actions runner
- `sub-RQ1_result/`: results and analysis files of sub-RQ1
- `docs/version_doc.md`: versions of all tools


## Start the services using powershell

Node.js service:
```
cd services/nodejs
npm install
npm start
```

Python service:
```
cd services/python
python -m venv .venv
.venv\Scripts\activate
pip install .
python src/app.py
```

Java service:
```
cd services/java
mvn compile
mvn exec:java "-Dexec.mainClass=io.github.shirley1997.thesis.Main"
```

## Send a request as a test event
```
Invoke-RestMethod -Uri "http://localhost:3000/events" -Method Post -ContentType "application/json" -Body '{"id":"event-123","type":"user.delete"}' | ConvertTo-Json -Depth 10
```