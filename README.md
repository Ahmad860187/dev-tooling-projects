# dev-tooling-projects

Small projects about the work around the code: building and testing a REST API, packaging services in Docker, profiling Python, running a CI pipeline in Jenkins, and shipping native installers for Windows and Linux.

| Folder | What's in it | Tools |
|---|---|---|
| [`users-api`](users-api) | Flask and SQLite REST API with CRUD endpoints, a Postman collection, 11 pytest tests and a Dockerfile | Flask, SQLite, Postman, pytest, Docker |
| [`docker`](docker) | Two small Flask services packaged as Docker images | Docker |
| [`profiling`](profiling) | One script profiled before and after an optimization, with three profilers and a coverage report | cProfile, line_profiler, memory_profiler, coverage |
| [`ci-pipeline`](ci-pipeline) | Jenkins pipeline that lints, tests, measures coverage, runs a security scan and deploys | Jenkins, flake8, pytest, coverage, bandit |
| [`installers`](installers) | A C++ program packaged as an MSI and a C program packaged as a .deb | WiX Toolset v3, dpkg |
| [`pybuilder-calculator`](pybuilder-calculator) | A small math module built, tested and packaged with PyBuilder | PyBuilder, unittest |

Each folder has its own README with the commands to run it.
