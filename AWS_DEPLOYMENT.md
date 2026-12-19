# Week 8 AWS Elastic Beanstalk Deployment Evidence

Fill out every field below after deploying `calculator-api-1.0.0.jar` to **AWS Elastic Beanstalk (Corretto 21 on Amazon Linux 2023)** and terminating the environment.

- **Student Name:** Riwaz Bajracharya
- **Student ID:** Riobazz (AWS Academy user5667510)
- **AWS Region:** `us-east-1`
- **Elastic Beanstalk URL:** http://ccd-week8-api-1797703537.eba-qp2ecvm9.us-east-1.elasticbeanstalk.com
- **POST `/api/calculate` Tested:** Yes (`POST /api/calculate` with `{"operation":"power","a":3,"b":4}` returned HTTP `201` `{"operation":"power","a":3.0,"b":4.0,"result":81.0,"timestamp":"2026-12-19T18:09:52.426933781Z"}`; `multiply` `6 * 7` returned HTTP `201` `42.0`; divide-by-zero returned HTTP `400` `{"error":"Cannot divide by zero"}`)
- **Cleanup Confirmed (EB Environment Terminated):** Yes. Terminated environment `ccd-week8-api-1797703537` and deleted application `ccd-week8-calculator-api` (`describe_applications` confirmed it was removed).

## Reflection & Observations
1. `GET /api/{operation}` is a read-only, idempotent query that computes and returns the result without mutating server state, whereas `POST /api/calculate` creates a new calculation entry in the server's in-memory `history` list (state-changing operation) and returns `201 Created`.
2. Both `rest_api_client.py` (Python `urllib.request`) and `RestApiClient` (Java 21 `HttpClient`) were tested against `http://ccd-week8-api-1797703537.eba-qp2ecvm9.us-east-1.elasticbeanstalk.com`:

   ```text
   POST /api/calculate [201] -> {"operation":"power","a":3.0,"b":4.0,"result":81.0,"timestamp":"2026-12-19T18:09:52.426933781Z"}
   POST /api/calculate [400] -> {"error":"Cannot divide by zero"}
   POST /api/calculate [201] -> {"operation":"multiply","a":6.0,"b":7.0,"result":42.0,"timestamp":"2026-12-19T18:09:58.155604380Z"}
   GET  /api/history   [200] -> [{"operation":"power","a":3.0,"b":4.0,"result":81.0,...},{"operation":"multiply","a":6.0,"b":7.0,"result":42.0,...}]
   ```
3. HTTP status codes communicate clear contract semantics to REST clients: `200 OK` indicates a successful query (`GET`), `201 Created` indicates a new resource/history entry was created (`POST /api/calculate`), and `400 Bad Request` indicates invalid client input (such as dividing by zero or an unknown operation) so clients can handle errors without treating them as server crashes (`500`).
4. Packaging with `mvn -f calculator-api/pom.xml clean package` produced the executable Spring Boot fat JAR `calculator-api-1.0.0.jar`, which deployed cleanly on `64bit Amazon Linux 2023 v4.14.8 running Corretto 21` (`SingleInstance`) with `Health: Green` (`Ok`).
5. Cleanup was verified by calling Elastic Beanstalk `delete_application(ApplicationName='ccd-week8-calculator-api', TerminateEnvByForce=True)` and confirming via `describe_applications` that no Week 8 Elastic Beanstalk applications remain.
