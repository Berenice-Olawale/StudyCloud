import json
import os
import urllib.request

BASE_URL = os.environ.get(
    "STUDYCLOUD_BASE_URL",
    "http://studycloud-alb-1556521309.eu-west-1.elb.amazonaws.com"
)


def lambda_handler(event, context):

    endpoints = {
        "frontend": BASE_URL,
        "backend": BASE_URL + "/api/health"
    }

    results = {}

    for service, url in endpoints.items():
        try:
            with urllib.request.urlopen(url, timeout=5) as response:
                status = response.status

                if service == "backend":
                    data = json.loads(response.read())

                    if data.get("status") != "healthy":
                        raise Exception("Backend is unhealthy")

                results[service] = {
                    "status": "Healthy",
                    "http_status": status
                }

        except Exception as e:
            results[service] = {
                "status": "Unhealthy",
                "error": str(e)
            }

    print(json.dumps(results))

    if any(r["status"] != "Healthy" for r in results.values()):
        raise Exception(json.dumps(results))

    return {
        "statusCode": 200,
        "body": json.dumps(results)
    }
