# Stormshield (SNS)

To our knowledge, Stormshield SNS firewalls cannot natively read an IP address list from a URL, as FortiGate or Palo Alto do. Two options exist:

- regularly import the addresses as objects (CSV import, or Stormshield Management Center for several firewalls);
- automate the update of an object group through the firewall API, for example with the official `stormshield.sns` Ansible collection.

The list to import:

```sh
curl -fsS -H "X-API-Key: $CTI_FORECAST_KEY" \
  "https://ctiforecast.com/v1/blocklist.txt?type=ip&days=30&header=0" > cti-forecast-ip.txt
```

Using Stormshield? Write to contact@ctiforecast.com and we will help you set up the method that suits your version.
