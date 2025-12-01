import re, os, json

ROOT = "../src"

rest_calls = []
kafka_calls = []

for root, dirs, files in os.walk(ROOT):
    for f in files:
        if f.endswith(".java"):
            path = os.path.join(root, f)
            content = open(path).read()

            # RestTemplate
            for m in re.finditer(r'RestTemplate.*?\.exchange\("([^"]+)"', content):
                rest_calls.append(m.group(1))

            # WebClient
            for m in re.finditer(r'WebClient\.create.*?\.get\("([^"]+)"', content):
                rest_calls.append(m.group(1))

            # KafkaTemplate
            for m in re.finditer(r'kafkaTemplate\.send\("([^"]+)"', content):
                kafka_calls.append(m.group(1))

output = {
    "rest": rest_calls,
    "kafka": kafka_calls
}

print(json.dumps(output, indent=4))
