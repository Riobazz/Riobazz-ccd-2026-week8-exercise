import json
import sys
import urllib.error
import urllib.request


def request_json(url: str, method: str = "GET", payload: dict | None = None) -> tuple[int, str]:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {"Content-Type": "application/json"} if payload is not None else {}
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req) as resp:
            return resp.status, resp.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read().decode("utf-8")


def main() -> None:
    default_base = "http://localhost:5000"
    if len(sys.argv) >= 5:
        base_url = sys.argv[1].rstrip("/")
        op = sys.argv[2].strip().lower()
        a = float(sys.argv[3])
        b = float(sys.argv[4])
    else:
        raw_url = input(f"Enter service base URL (press Enter for {default_base}): ").strip()
        base_url = raw_url.rstrip("/") if raw_url else default_base
        op = input("Enter operation (add/subtract/multiply/divide/power): ").strip().lower()
        a = float(input("Enter number a: ").strip())
        b = float(input("Enter number b: ").strip())

    status, body = request_json(
        f"{base_url}/api/calculate",
        method="POST",
        payload={"operation": op, "a": a, "b": b},
    )
    print(f"\nPOST /api/calculate [{status}] -> {body}")

    h_status, h_body = request_json(f"{base_url}/api/history")
    print(f"GET  /api/history   [{h_status}] -> {h_body}")


if __name__ == "__main__":
    main()
