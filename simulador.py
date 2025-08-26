import ssl, time, json, random
import paho.mqtt.client as mqtt

ENDPOINT = "abp3g63ioygsr-ats.iot.us-east-1.amazonaws.com"  # <— tu endpoint
PORT = 8883
TOPIC = "telemetria/paciente/001"
CLIENT_ID = "sensor-sim-01"

CA   = "AmazonRootCA1.pem"
CERT = "certificate.pem.crt"
KEY  = "private.pem.key"

def payload():
    return {
        "paciente_id": "001",
        "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "hr": random.randint(55, 130),
        "sistolica": random.randint(100, 175),
        "diastolica": random.randint(60, 110),
        "spo2": random.randint(88, 99),
        "glucosa": random.randint(60, 220),
        "temp": round(random.uniform(36.0, 39.5), 1),
        "sintomas": random.choice([[], ["mareo"], ["dolor_torax"], ["palpitaciones"], ["sudor_frio"]])
    }

client = mqtt.Client(client_id=CLIENT_ID)
client.tls_set(ca_certs=CA, certfile=CERT, keyfile=KEY,
               cert_reqs=ssl.CERT_REQUIRED, tls_version=ssl.PROTOCOL_TLSv1_2)
client.connect(ENDPOINT, PORT, keepalive=60)

while True:
    msg = payload()
    client.publish(TOPIC, json.dumps(msg), qos=1)
    print("Publicado:", msg)
    time.sleep(5)
