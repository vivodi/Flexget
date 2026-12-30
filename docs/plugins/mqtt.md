# mqtt

:::{tip}
MQTT is a part of the [notifier](/plugins/index.md#notifier-services-output) plugin system.
:::

## Configuration

| Option                  | Type    | Description                                                                                          | Default    |
| ----------------------- | ------- | ---------------------------------------------------------------------------------------------------- | ---------- |
| **broker_address**      | string  | MQTT broker hostname or address. **Required**                                                        |            |
| **topic**               | string  | MQTT topic to publish notifications to. **Required**                                                 |            |
| broker_port             | integer | MQTT broker port.                                                                                    | `1883`     |
| broker_timeout          | integer | Connection keepalive and loop timeout in seconds.                                                    | `30`       |
| broker_transport        | string  | Transport protocol. Can be `tcp` or `websockets`.                                                    | `tcp`      |
| broker_protocol         | string  | MQTT protocol version. Can be `MQTTv31` or `MQTTv311`.                                               | `MQTTv311` |
| username                | string  | Username for MQTT broker authentication.                                                             |            |
| password                | string  | Password for MQTT broker authentication. Requires `username`.                                        |            |
| encrypted_communication | boolean | Enable SSL/TLS encrypted communication (also enabled automatically when `certificates` is provided). | `False`    |
| certificates            | object  | SSL/TLS certificate settings (see [`certificates`](#certificates) below).                            |            |
| qos                     | integer | MQTT Quality of Service level (`0`, `1`, or `2`).                                                    | `0`        |
| retain                  | boolean | Whether the broker should retain the last published message for the topic.                           | `False`    |

### `certificates`

| Option               | Type    | Description                                                                                                                                    | Default |
| -------------------- | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| broker_ca_cert       | string  | Path to the PEM-encoded broker CA certificate file.                                                                                            |         |
| client_cert          | string  | Path to the client certificate file.                                                                                                           |         |
| client_key           | string  | Path to the client private key file.                                                                                                           |         |
| validate_broker_cert | boolean | Validate the broker's TLS certificate and hostname. Disabling this is insecure.                                                                | `True`  |
| tls_version          | string  | TLS protocol version (`tlsv1.2`, `tlsv1.1`, `tlsv1`, or `""`). If omitted or empty, the highest version supported by both sides is negotiated. |         |

```yaml
broker_address: "iot.eclipse.org"
topic: "flexget/notifications"
[broker_port: 1883]
[broker_timeout: 30]
[broker_transport: ['tcp','websockets'] ]
[broker_protocol: ['MQTTv31', 'MQTTv311'] ]
[username: yourUsernameHere]
[password: yourPasswordHere]
[encrypted_communication: True/False]
[certificates:
    broker_ca_cert: /path/to/pem/encoded/broker_ca_certificate.crt
    client_cert: /path/to/pem/encoded/client_certificate.crt
    client_key: /path/to/pem/encoded/client_certificate.key
    validate_broker_cert: True/False
    tls_version: ['tlsv1.2', 'tlsv1.1', 'tlsv1']
]
[qos: [0,1,2] ]
[retain: True/False]
```
