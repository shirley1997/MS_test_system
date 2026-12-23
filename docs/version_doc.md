# Tool versions used in the thesis
## Stand: 23.12.2026

## node.js
- Node.js: v24.18.0
- npm: 11.16.0
- express: 5.2.1 (declared as `^5.2.1` in `services/nodejs/package.json`)

## python
- Python: 3.12.4
- pip: 26.2.1
- requests: 2.32.5
- build: 1.2.2
- twine: 6.1.0 (keyring: 25.7.0, packaging: 26.2, requests: 2.32.5, requests-toolbelt: 1.0.0, urllib3: 2.7.0, id: 1.6.1)
- flask: 3.1.1
- python-dotenv-1.2.2
- setuptools: >=80.7.1 (build backend `setuptools.build_meta` of the internal and attacker-controlled Python packages)

## java
- java 25.0.3 2026-04-21 LTS
  - Java(TM) SE Runtime Environment (build 25.0.3+9-LTS-195)
  - Java HotSpot(TM) 64-Bit Server VM (build 25.0.3+9-LTS-195, mixed mode, sharing)
- javac 25.0.3 (JDK compiler)
- javalin 7.2.2
- jackson-databind 2.21.2
- maven-compiler-plugin 3.15.0 (Java service)
- junit-jupiter 6.0.2 (scope is set to test) 
- maven-surefire-plugin 3.5.0 (unit tests of the internal Java packages)

### For publishing packages on maven central public regitry
- Gpg4win 5.1.0
- maven-gpg-plugin 3.2.8
- central-publishing-maven-plugin 0.10.0
- maven-javadoc-plugin 3.12.0
- maven-source-plugin 3.4.0

## Maven
- Apache Maven 3.9.16 (2bdd9fddda4b155ebf8000e807eb73fd829a51d5)
- Maven home: `C:\Program Files\Apache\apache-maven-3.9.16`
- Java version: 25.0.3, vendor: Oracle Corporation, runtime: `C:\Program Files\Java\jdk-25.0.3`
- Default locale: de_DE, platform encoding: UTF-8
- OS name: "windows 10", version: "10.0", arch: "amd64", family: "windows"

## Sonatype Nexus Repository
- Nexus community Edition Docker image: `sonatype/nexus3:3.93.2` ([sonatype/nexus3](https://hub.docker.com/r/sonatype/nexus3/))
- Nexus anonymous access: enabled


## Git
- git version 2.45.2.windows.1

## Docker
Docker Desktop with WSL 2 backend
- **Docker Desktop 4.79.0** 
- **Docker Engine 29.5.3** 
- **Docker Compose v5.1.4** 
- Docker Desktop updates disabled for the whole thesis duration


## Github Runner
- v2.335.1
- (keep the current version. only manally update it in runner dockerfile if this version is deprecated)
- v2.338.0 (update 10.10.2026: v2.335.1 is deprecated. RUNNER_VERSION and RUNNER_SHA256 changed in both runner Dockerfiles, runner images rebuilt. Used for the second and third run of the main experiment and for sub-RQ2)

## Runner images (Docker)
`infrastructure/runner/Dockerfile` (sub-RQ1) and `infrastructure/runner_sca/Dockerfile` (sub-RQ2 = copy of the sub-RQ1 Dockerfile + SCA tools)
- base image: `ubuntu:24.04`
- Node.js 24.18.0 + npm 11.16.0
- Python 3.12.4
- pip==26.2.1
- Java: `temurin-25-jdk` 
- Maven 3.9.16
- Git: installed with APT (version not pinned in the Dockerfile)
- GitHub Actions runner binary: 2.338.0 



## SCA tools (sub-RQ2)
In the runner image `runner_sca`:
- Trivy 0.75.0
- DepGate 0.10.0
- super-confused 1.2.0
- snync 1.3.4 
- lockaudit 0.1.0
- DepCheck: no release version, pinned by commit `3c55d2905c8f1852e98e8ba96f38fbd9a3ed91b0` (BlackHatExploitation/depcheck)

## CI pipelines and automation
- maven-lockfile 5.17.3 (`io.github.chains-project:maven-lockfile:5.17.3`)
- GitHub Actions: `actions/checkout@v7`, `actions/upload-artifact@v7`
- GitHub REST API: `X-GitHub-Api-Version: 2026-03-10`

