# MQTT plugin

This plugin subscribes to MQTT topics and makes received message payloads available in lcd4linux expressions. It uses a background process to maintain a persistent connection to the MQTT broker, so network latency does not affect display timing.

---

## Dependencies

Requires [libmosquitto](https://mosquitto.org/) (the Mosquitto C client library).

- Debian/Ubuntu: `sudo apt install libmosquitto-dev`
- FreeBSD: `pkg install mosquitto`
- Build: `./configure --with-plugins=mqtt`

---

## Configuration

```
Plugin MQTT {
    broker    'mqtt.example.com'
    port      1883
#    user      'myuser'
#    password  'mypass'
#    clientid  'lcd4linux-001'

    # TLS (presence of cafile enables TLS)
#    cafile    '/etc/ssl/certs/ca-certificates.crt'
#    certfile  '/path/to/client.crt'
#    keyfile   '/path/to/client.key'

    # Topics to subscribe (numbered sequentially)
    topic1    'home/sensors/temperature'
    topic2    'home/sensors/humidity'
    topic3    'home/status/#'
}
```

### Options

| Option | Required | Default | Description |
| --- | --- | --- | --- |
| broker | no | localhost | MQTT broker hostname or IP address |
| port | no | 1883 | Broker port (typically 8883 for TLS) |
| user | no | (none) | Username for authentication |
| password | no | (none) | Password for authentication |
| clientid | no | (auto) | MQTT client identifier; auto-generated if omitted |
| cafile | no | (none) | CA certificate file path; presence enables TLS |
| certfile | no | (none) | Client certificate for mutual TLS |
| keyfile | no | (none) | Client private key for mutual TLS |
| topic1..N | yes | (none) | Topics to subscribe; MQTT wildcards (+ and #) supported |

---

## Functions

| mqtt::topic(name) | returns the last received payload for the given topic as a string |
| --- | --- |
| mqtt::age(name) | returns milliseconds since the last message was received on the topic |
| mqtt::connected() | returns 1 if connected to the broker, 0 otherwise |

*name* is the exact MQTT topic string as it arrives from the broker (not the subscription pattern). For example, if you subscribe to `home/sensors/#`, query with the actual topic like `mqtt::topic('home/sensors/temperature')`.

MQTT payloads are returned as strings. When used in arithmetic expressions, the evaluator automatically converts numeric strings to numbers.

---

## Example

```
Plugin MQTT {
    broker    'localhost'
    port      1883
    topic1    'home/sensors/temperature'
    topic2    'home/sensors/humidity'
}

Widget Temperature {
    class      'Text'
    expression mqtt::topic('home/sensors/temperature') . ' C'
    prefix     'Temp: '
    width      16
    align      'L'
    update     1000
}

Widget Humidity {
    class      'Text'
    expression mqtt::topic('home/sensors/humidity') . ' %'
    prefix     'Hum:  '
    width      16
    align      'L'
    update     1000
}

Widget MqttStatus {
    class      'Text'
    expression mqtt::connected() ? 'MQTT:OK' : 'MQTT:--'
    width      7
    align      'L'
    update     5000
}
```

---

## Notes

- The plugin uses a background process (fork) for the MQTT connection, so display timing is not affected by network latency or reconnection delays.
- Reconnection to the broker is handled automatically with a 1-5 second backoff.
- Up to 64 unique topics can be tracked simultaneously.
- Payloads longer than 767 bytes are truncated.

---
